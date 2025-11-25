"""
Enterprise Agent Manager - Central coordinator for the GEB-EnterpriseDevColony
"""

import asyncio
from typing import Any, Dict, List, Optional, Type
from datetime import datetime
from dataclasses import dataclass
from enum import Enum
import uuid
import logging
from concurrent.futures import ThreadPoolExecutor

from .memory import ColonyMemory, MemoryType
from .task_router import TaskRouter, Task, TaskStatus, TaskPriority, SubTask
from .enterprise_governance import EnterpriseGovernance, RiskLevel

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class AgentStatus(str, Enum):
    IDLE = "idle"
    BUSY = "busy"
    ERROR = "error"
    OFFLINE = "offline"


@dataclass
class AgentInfo:
    """Information about a registered agent"""
    agent_id: str
    agent_type: str
    name: str
    description: str
    status: AgentStatus = AgentStatus.IDLE
    current_task: Optional[str] = None
    tasks_completed: int = 0
    last_active: Optional[str] = None


class EnterpriseAgentManager:
    """
    Enterprise Agent Manager

    Central coordinator for the GEB-EnterpriseDevColony multiagent system.
    Manages agent lifecycle, task distribution, and result consolidation.
    """

    def __init__(
        self,
        memory_path: Optional[str] = None,
        max_concurrent_tasks: int = 10
    ):
        self.memory = ColonyMemory(persist_path=memory_path)
        self.task_router = TaskRouter()
        self.governance = EnterpriseGovernance()

        self._agents: Dict[str, AgentInfo] = {}
        self._agent_instances: Dict[str, Any] = {}
        self._executor = ThreadPoolExecutor(max_workers=max_concurrent_tasks)

        self._running = False
        self._task_queue: asyncio.Queue = None

        logger.info("Enterprise Agent Manager initialized")

    def register_agent(
        self,
        agent_instance: Any,
        agent_type: str,
        name: str,
        description: str
    ) -> str:
        """Register a new agent with the colony"""
        agent_id = str(uuid.uuid4())

        info = AgentInfo(
            agent_id=agent_id,
            agent_type=agent_type,
            name=name,
            description=description
        )

        self._agents[agent_id] = info
        self._agent_instances[agent_id] = agent_instance

        # Store in memory
        self.memory.store(
            memory_id=f"agent_registration_{agent_id}",
            memory_type=MemoryType.LONG_TERM,
            category="agent_registry",
            content={
                "agent_id": agent_id,
                "agent_type": agent_type,
                "name": name,
                "description": description,
                "registered_at": datetime.utcnow().isoformat()
            },
            agent_id=agent_id
        )

        logger.info(f"Agent registered: {name} ({agent_type})")
        return agent_id

    def unregister_agent(self, agent_id: str) -> bool:
        """Unregister an agent from the colony"""
        if agent_id in self._agents:
            del self._agents[agent_id]
            if agent_id in self._agent_instances:
                del self._agent_instances[agent_id]
            logger.info(f"Agent unregistered: {agent_id}")
            return True
        return False

    def get_agent_by_type(self, agent_type: str) -> Optional[Any]:
        """Get an agent instance by type"""
        for agent_id, info in self._agents.items():
            if info.agent_type == agent_type:
                return self._agent_instances.get(agent_id)
        return None

    def get_agents_by_type(self, agent_type: str) -> List[Any]:
        """Get all agents of a specific type"""
        agents = []
        for agent_id, info in self._agents.items():
            if info.agent_type == agent_type:
                agent = self._agent_instances.get(agent_id)
                if agent:
                    agents.append(agent)
        return agents

    async def submit_task(
        self,
        description: str,
        priority: TaskPriority = TaskPriority.MEDIUM,
        metadata: Optional[Dict[str, Any]] = None
    ) -> Task:
        """Submit a new task to the colony"""
        task = self.task_router.create_task(
            description=description,
            priority=priority,
            metadata=metadata or {}
        )

        # Store task in memory
        self.memory.store(
            memory_id=f"task_{task.id}",
            memory_type=MemoryType.SHORT_TERM,
            category="tasks",
            content={
                "task_id": task.id,
                "description": description,
                "task_type": task.task_type,
                "priority": priority.value,
                "subtasks": len(task.subtasks)
            },
            task_id=task.id
        )

        logger.info(f"Task submitted: {task.id} ({task.task_type})")

        # Process the task
        await self._process_task(task)

        return task

    async def _process_task(self, task: Task):
        """Process a task by distributing subtasks to agents"""
        task.status = TaskStatus.IN_PROGRESS

        # Process subtasks concurrently
        tasks = []
        for subtask in task.subtasks:
            tasks.append(self._execute_subtask(task.id, subtask))

        results = await asyncio.gather(*tasks, return_exceptions=True)

        # Handle results
        for i, result in enumerate(results):
            subtask = task.subtasks[i]
            if isinstance(result, Exception):
                logger.error(f"Subtask {subtask.id} failed: {result}")
                self.task_router.update_subtask_status(
                    task.id, subtask.id, TaskStatus.FAILED,
                    {"error": str(result)}
                )
            else:
                self.task_router.update_subtask_status(
                    task.id, subtask.id, TaskStatus.COMPLETED, result
                )

        # Generate consolidated report
        if task.status == TaskStatus.COMPLETED:
            report = self._generate_consolidated_report(task)
            task.result = report

            # Store result in memory
            self.memory.store(
                memory_id=f"task_result_{task.id}",
                memory_type=MemoryType.SHORT_TERM,
                category="task_results",
                content=report,
                task_id=task.id
            )

    async def _execute_subtask(self, task_id: str, subtask: SubTask) -> Dict[str, Any]:
        """Execute a single subtask with the appropriate agent"""
        agent = self.get_agent_by_type(subtask.agent_type)

        if not agent:
            logger.warning(f"No agent found for type: {subtask.agent_type}")
            return {
                "status": "skipped",
                "reason": f"No agent available for type: {subtask.agent_type}"
            }

        # Update agent status
        for agent_id, info in self._agents.items():
            if info.agent_type == subtask.agent_type:
                info.status = AgentStatus.BUSY
                info.current_task = subtask.id
                info.last_active = datetime.utcnow().isoformat()
                break

        try:
            # Execute agent's process method
            if hasattr(agent, 'process'):
                if asyncio.iscoroutinefunction(agent.process):
                    result = await agent.process(subtask.description)
                else:
                    loop = asyncio.get_event_loop()
                    result = await loop.run_in_executor(
                        self._executor,
                        agent.process,
                        subtask.description
                    )
            else:
                result = {"status": "error", "reason": "Agent has no process method"}

            # Update agent status back to idle
            for agent_id, info in self._agents.items():
                if info.agent_type == subtask.agent_type:
                    info.status = AgentStatus.IDLE
                    info.current_task = None
                    info.tasks_completed += 1
                    break

            return result

        except Exception as e:
            logger.error(f"Error executing subtask: {e}")
            raise

    def _generate_consolidated_report(self, task: Task) -> Dict[str, Any]:
        """Generate a consolidated report from all subtask results"""
        report = {
            "task_id": task.id,
            "description": task.description,
            "task_type": task.task_type,
            "status": task.status.value,
            "completed_at": task.completed_at,
            "summary": {
                "total_subtasks": len(task.subtasks),
                "completed": sum(1 for st in task.subtasks if st.status == TaskStatus.COMPLETED),
                "failed": sum(1 for st in task.subtasks if st.status == TaskStatus.FAILED)
            },
            "agent_reports": {},
            "recommendations": [],
            "risks": [],
            "patches": [],
            "compliance_issues": []
        }

        for subtask in task.subtasks:
            if subtask.result:
                report["agent_reports"][subtask.agent_type] = subtask.result

                # Extract specific items from results
                if "recommendations" in subtask.result:
                    report["recommendations"].extend(subtask.result["recommendations"])
                if "risks" in subtask.result:
                    report["risks"].extend(subtask.result["risks"])
                if "patches" in subtask.result:
                    report["patches"].extend(subtask.result["patches"])
                if "compliance_issues" in subtask.result:
                    report["compliance_issues"].extend(subtask.result["compliance_issues"])

        return report

    def get_colony_status(self) -> Dict[str, Any]:
        """Get the current status of the colony"""
        return {
            "timestamp": datetime.utcnow().isoformat(),
            "agents": {
                "total": len(self._agents),
                "by_status": {
                    status.value: sum(1 for a in self._agents.values() if a.status == status)
                    for status in AgentStatus
                },
                "details": [
                    {
                        "agent_id": info.agent_id,
                        "type": info.agent_type,
                        "name": info.name,
                        "status": info.status.value,
                        "tasks_completed": info.tasks_completed
                    }
                    for info in self._agents.values()
                ]
            },
            "tasks": {
                "total": len(self.task_router.tasks),
                "by_status": {
                    status.value: sum(
                        1 for t in self.task_router.tasks.values()
                        if t.status == status
                    )
                    for status in TaskStatus
                }
            },
            "memory": self.memory.get_stats(),
            "governance": {
                "total_rules": len(self.governance.rules),
                "violations": len(self.governance.violations),
                "risk_assessment": self.governance.get_risk_assessment()
            }
        }

    def get_task_report(self, task_id: str) -> Optional[Dict[str, Any]]:
        """Get the full report for a completed task"""
        task = self.task_router.get_task(task_id)
        if not task:
            return None

        return {
            "task": self.task_router.get_task_status(task_id),
            "result": task.result,
            "memory_context": self.memory.get_task_context(task_id)
        }

    def get_all_agents(self) -> List[Dict[str, Any]]:
        """Get information about all registered agents"""
        return [
            {
                "agent_id": info.agent_id,
                "type": info.agent_type,
                "name": info.name,
                "description": info.description,
                "status": info.status.value,
                "tasks_completed": info.tasks_completed,
                "last_active": info.last_active
            }
            for info in self._agents.values()
        ]

    def approve_decision(self, memory_id: str) -> bool:
        """Approve a decision made by an agent (human validation)"""
        return self.memory.approve(memory_id, promote_to_long_term=True)

    async def run_compliance_audit(self) -> Dict[str, Any]:
        """Run a full compliance audit across the colony"""
        audit_results = {
            "audit_id": str(uuid.uuid4()),
            "timestamp": datetime.utcnow().isoformat(),
            "frameworks": {}
        }

        # Get compliance agent
        compliance_agent = self.get_agent_by_type("compliance")

        if compliance_agent and hasattr(compliance_agent, 'full_audit'):
            if asyncio.iscoroutinefunction(compliance_agent.full_audit):
                framework_results = await compliance_agent.full_audit()
            else:
                framework_results = compliance_agent.full_audit()

            audit_results["frameworks"] = framework_results

        # Generate governance report
        audit_results["governance_report"] = self.governance.generate_compliance_report()

        return audit_results

    def create_sprint(
        self,
        name: str,
        goal: str,
        tasks: List[str],
        duration_days: int = 14
    ) -> Dict[str, Any]:
        """Create a new sprint with tasks"""
        sprint_id = str(uuid.uuid4())

        sprint = {
            "sprint_id": sprint_id,
            "name": name,
            "goal": goal,
            "duration_days": duration_days,
            "created_at": datetime.utcnow().isoformat(),
            "tasks": [],
            "status": "planning"
        }

        # Create tasks for the sprint
        for task_desc in tasks:
            task = self.task_router.create_task(task_desc)
            sprint["tasks"].append(task.id)

        # Store sprint in memory
        self.memory.store(
            memory_id=f"sprint_{sprint_id}",
            memory_type=MemoryType.SHORT_TERM,
            category="sprints",
            content=sprint
        )

        # Notify scrum master agent
        scrum_master = self.get_agent_by_type("scrum_master")
        if scrum_master and hasattr(scrum_master, 'plan_sprint'):
            scrum_master.plan_sprint(sprint)

        return sprint

    def shutdown(self):
        """Shutdown the agent manager"""
        self._executor.shutdown(wait=True)
        logger.info("Enterprise Agent Manager shutdown complete")


# Factory function to create a fully configured colony
def create_enterprise_colony(memory_path: Optional[str] = None) -> EnterpriseAgentManager:
    """
    Create and configure a complete enterprise colony with all agents
    """
    manager = EnterpriseAgentManager(memory_path=memory_path)

    # Import and register all agents
    try:
        from ..agents import (
            ArchitectAgent,
            BackendJavaAgent,
            BackendNodeAgent,
            FrontendReactAgent,
            DatabaseAgent,
            QAAgent,
            SecurityAgent,
            CyberDefenseAgent,
            ComplianceAgent,
            SREAgent,
            DevOpsAgent,
            InfraAgent,
            ProductOwnerAgent,
            ScrumMasterAgent,
            ProjectManagerAgent,
            IntegrationAgent
        )

        agents_config = [
            (ArchitectAgent(), "architect", "Architect Agent", "Designs solutions and architecture"),
            (BackendJavaAgent(), "backend_java", "Backend Java Agent", "Reviews Java/Spring Boot code"),
            (BackendNodeAgent(), "backend_node", "Backend Node Agent", "Reviews Node.js/Express code"),
            (FrontendReactAgent(), "frontend_react", "Frontend React Agent", "Reviews React frontend"),
            (DatabaseAgent(), "database", "Database Agent", "Analyzes PostgreSQL databases"),
            (QAAgent(), "qa", "QA Agent", "Evaluates test coverage and quality"),
            (SecurityAgent(), "security", "Security Agent", "DevSecOps and vulnerability analysis"),
            (CyberDefenseAgent(), "cyberdefense", "CyberDefense Agent", "Simulates attacks and defenses"),
            (ComplianceAgent(), "compliance", "Compliance Agent", "Checks compliance requirements"),
            (SREAgent(), "sre", "SRE Agent", "Reliability and observability"),
            (DevOpsAgent(), "devops", "DevOps Agent", "CI/CD and automation"),
            (InfraAgent(), "infra", "Infrastructure Agent", "Server and container management"),
            (ProductOwnerAgent(), "product_owner", "Product Owner Agent", "Requirements and user stories"),
            (ScrumMasterAgent(), "scrum_master", "Scrum Master Agent", "Sprint management"),
            (ProjectManagerAgent(), "project_manager", "Project Manager Agent", "Planning and risk management"),
            (IntegrationAgent(), "integration", "Integration Agent", "Patches and PRs")
        ]

        for agent_instance, agent_type, name, description in agents_config:
            manager.register_agent(agent_instance, agent_type, name, description)

        logger.info("Enterprise colony fully configured with all agents")

    except ImportError as e:
        logger.warning(f"Could not import all agents: {e}")

    return manager
