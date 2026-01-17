"""
Task Router - Intelligent task classification and distribution
"""

import re
from typing import Any, Dict, List, Optional, Tuple
from dataclasses import dataclass, field
from enum import Enum
from datetime import datetime
import uuid


class TaskPriority(str, Enum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    CRITICAL = "critical"


class TaskStatus(str, Enum):
    PENDING = "pending"
    IN_PROGRESS = "in_progress"
    COMPLETED = "completed"
    FAILED = "failed"
    BLOCKED = "blocked"


@dataclass
class SubTask:
    """A subtask assigned to a specific agent"""
    id: str
    parent_task_id: str
    agent_type: str
    description: str
    status: TaskStatus = TaskStatus.PENDING
    result: Optional[Dict[str, Any]] = None
    created_at: str = ""
    completed_at: Optional[str] = None

    def __post_init__(self):
        if not self.created_at:
            self.created_at = datetime.utcnow().isoformat()


@dataclass
class Task:
    """Main task container"""
    id: str
    description: str
    task_type: str
    priority: TaskPriority = TaskPriority.MEDIUM
    status: TaskStatus = TaskStatus.PENDING
    subtasks: List[SubTask] = field(default_factory=list)
    metadata: Dict[str, Any] = field(default_factory=dict)
    created_at: str = ""
    completed_at: Optional[str] = None
    result: Optional[Dict[str, Any]] = None

    def __post_init__(self):
        if not self.created_at:
            self.created_at = datetime.utcnow().isoformat()


class TaskRouter:
    """
    Intelligent Task Router

    Analyzes incoming tasks and routes them to appropriate agents
    based on content analysis and keyword matching.
    """

    # Agent routing patterns
    AGENT_PATTERNS = {
        "architect": [
            r"arquitectura", r"architecture", r"diseño.*sistema", r"system.*design",
            r"microservicio", r"microservice", r"patrón", r"pattern", r"diagrama",
            r"dependencia", r"dependency", r"integración.*sistema", r"system.*integration"
        ],
        "backend_java": [
            r"java", r"spring", r"boot", r"maven", r"gradle", r"junit",
            r"hibernate", r"jpa", r"servlet", r"tomcat", r"\.java$"
        ],
        "backend_node": [
            r"node", r"express", r"npm", r"yarn", r"javascript.*backend",
            r"typescript.*backend", r"middleware", r"api.*rest", r"rest.*api"
        ],
        "frontend_react": [
            r"react", r"frontend", r"componente", r"component", r"hook",
            r"estado", r"state", r"redux", r"jsx", r"tsx", r"css", r"ui", r"ux"
        ],
        "database": [
            r"postgres", r"postgresql", r"sql", r"database", r"tabla", r"table",
            r"índice", r"index", r"query", r"consulta", r"migración", r"migration",
            r"normalización", r"normalization", r"explain", r"analyze"
        ],
        "qa": [
            r"test", r"prueba", r"cobertura", r"coverage", r"calidad", r"quality",
            r"e2e", r"unitaria", r"unit", r"jest", r"mocha", r"cypress", r"selenium"
        ],
        "security": [
            r"seguridad", r"security", r"vulnerabilidad", r"vulnerability", r"cve",
            r"owasp", r"inyección", r"injection", r"xss", r"csrf", r"autenticación",
            r"authentication", r"autorización", r"authorization", r"cifrado", r"encryption"
        ],
        "cyberdefense": [
            r"ataque", r"attack", r"defensa", r"defense", r"ddos", r"penetración",
            r"penetration", r"exploit", r"resiliencia.*seguridad", r"security.*resilience",
            r"simulación.*ataque", r"attack.*simulation"
        ],
        "compliance": [
            r"compliance", r"cumplimiento", r"iso.*27001", r"gdpr", r"regulación",
            r"regulation", r"auditoría", r"audit", r"normativa", r"evidencia", r"evidence"
        ],
        "sre": [
            r"sre", r"reliability", r"confiabilidad", r"sli", r"slo", r"sla",
            r"observabilidad", r"observability", r"métrica", r"metric", r"log",
            r"trace", r"monitoreo", r"monitoring", r"alerta", r"alert"
        ],
        "devops": [
            r"devops", r"ci/?cd", r"pipeline", r"jenkins", r"github.*action",
            r"gitlab.*ci", r"deployment", r"despliegue", r"release", r"automatización"
        ],
        "infra": [
            r"infraestructura", r"infrastructure", r"servidor", r"server",
            r"contenedor", r"container", r"docker", r"kubernetes", r"k8s",
            r"escala", r"scale", r"load.*balancer", r"balanceador"
        ],
        "product_owner": [
            r"requisito", r"requirement", r"historia.*usuario", r"user.*story",
            r"funcionalidad", r"feature", r"producto", r"product", r"backlog",
            r"prioridad.*negocio", r"business.*priority"
        ],
        "scrum_master": [
            r"sprint", r"scrum", r"bloqueo", r"blocker", r"impedimento",
            r"impediment", r"daily", r"retrospectiva", r"retrospective",
            r"velocidad", r"velocity"
        ],
        "project_manager": [
            r"proyecto", r"project", r"planificación", r"planning", r"roadmap",
            r"riesgo", r"risk", r"recurso", r"resource", r"timeline", r"milestone",
            r"presupuesto", r"budget"
        ],
        "integration": [
            r"pull.*request", r"pr", r"merge", r"parche", r"patch", r"diff",
            r"integración.*código", r"code.*integration", r"fusión", r"fusion"
        ]
    }

    # Task type patterns
    TASK_TYPE_PATTERNS = {
        "audit": [r"audita", r"audit", r"revisa", r"review", r"analiza", r"analyze"],
        "optimize": [r"optimiza", r"optimize", r"mejora", r"improve", r"performance"],
        "fix": [r"arregla", r"fix", r"corrige", r"correct", r"bug", r"error"],
        "create": [r"crea", r"create", r"genera", r"generate", r"nuevo", r"new"],
        "refactor": [r"refactoriza", r"refactor", r"reestructura", r"restructure"],
        "document": [r"documenta", r"document", r"readme", r"comentario", r"comment"],
        "test": [r"prueba", r"test", r"verifica", r"verify", r"valida", r"validate"],
        "deploy": [r"despliega", r"deploy", r"publica", r"publish", r"release"],
        "plan": [r"planifica", r"plan", r"diseña", r"design", r"arquitectura"]
    }

    def __init__(self):
        self.tasks: Dict[str, Task] = {}
        self._compile_patterns()

    def _compile_patterns(self):
        """Compile regex patterns for efficiency"""
        self._compiled_agent_patterns = {
            agent: [re.compile(p, re.IGNORECASE) for p in patterns]
            for agent, patterns in self.AGENT_PATTERNS.items()
        }

        self._compiled_task_patterns = {
            task_type: [re.compile(p, re.IGNORECASE) for p in patterns]
            for task_type, patterns in self.TASK_TYPE_PATTERNS.items()
        }

    def classify_task(self, description: str, metadata: Optional[Dict[str, Any]] = None) -> Tuple[str, List[str]]:
        """
        Classify a task description and determine relevant agents

        Args:
            description: Task description
            metadata: Optional metadata including department selection

        Returns:
            Tuple of (task_type, list of relevant agent types)
        """
        # Department-based routing (priority over regex analysis)
        if metadata and "department" in metadata:
            department = metadata["department"]

            # Predefined department agent mappings
            department_mappings = {
                "management": ["product_owner", "project_manager", "scrum_master"],
                "migration": ["architect", "backend_java", "qa"],
                "security_audit": ["security", "cyberdefense", "compliance"],
            }

            if department in department_mappings:
                # Force assignment to department-specific agents
                relevant_agents = department_mappings[department]
                task_type = department  # Use department as task type
                return task_type, relevant_agents

        # If no department or department="automatic", use regex-based classification

        # Determine task type
        task_type = "general"
        max_task_matches = 0

        for ttype, patterns in self._compiled_task_patterns.items():
            matches = sum(1 for p in patterns if p.search(description))
            if matches > max_task_matches:
                max_task_matches = matches
                task_type = ttype

        # Determine relevant agents
        agent_scores = {}

        for agent, patterns in self._compiled_agent_patterns.items():
            score = sum(1 for p in patterns if p.search(description))
            if score > 0:
                agent_scores[agent] = score

        # Sort agents by score and return top ones
        sorted_agents = sorted(agent_scores.items(), key=lambda x: x[1], reverse=True)
        relevant_agents = [agent for agent, _ in sorted_agents]

        # If no specific agents matched, assign to architect for analysis
        if not relevant_agents:
            relevant_agents = ["architect"]

        return task_type, relevant_agents

    def create_task(
        self,
        description: str,
        priority: TaskPriority = TaskPriority.MEDIUM,
        metadata: Optional[Dict[str, Any]] = None
    ) -> Task:
        """Create a new task and generate subtasks"""
        task_id = str(uuid.uuid4())
        task_type, agents = self.classify_task(description, metadata)

        task = Task(
            id=task_id,
            description=description,
            task_type=task_type,
            priority=priority,
            metadata=metadata or {}
        )

        # Generate subtasks for each relevant agent
        subtasks = self._generate_subtasks(task, agents)
        task.subtasks = subtasks

        self.tasks[task_id] = task
        return task

    def _generate_subtasks(self, task: Task, agents: List[str]) -> List[SubTask]:
        """Generate subtasks based on task type and assigned agents"""
        subtasks = []

        for agent in agents:
            subtask_desc = self._create_subtask_description(task, agent)

            subtask = SubTask(
                id=str(uuid.uuid4()),
                parent_task_id=task.id,
                agent_type=agent,
                description=subtask_desc
            )
            subtasks.append(subtask)

        return subtasks

    def _create_subtask_description(self, task: Task, agent: str) -> str:
        """Create specific subtask description for an agent"""
        base = task.description

        agent_actions = {
            "architect": f"Analyze architecture and design for: {base}",
            "backend_java": f"Review and analyze Java/Spring Boot code for: {base}",
            "backend_node": f"Review and analyze Node.js/Express code for: {base}",
            "frontend_react": f"Review and analyze React frontend for: {base}",
            "database": f"Analyze database schema and queries for: {base}",
            "qa": f"Evaluate test coverage and quality for: {base}",
            "security": f"Perform security analysis for: {base}",
            "cyberdefense": f"Evaluate cyber defense posture for: {base}",
            "compliance": f"Check compliance requirements for: {base}",
            "sre": f"Analyze reliability and observability for: {base}",
            "devops": f"Review CI/CD and automation for: {base}",
            "infra": f"Analyze infrastructure requirements for: {base}",
            "product_owner": f"Define user stories and requirements for: {base}",
            "scrum_master": f"Plan sprint and identify blockers for: {base}",
            "project_manager": f"Create project plan and assess risks for: {base}",
            "integration": f"Prepare integration and patches for: {base}"
        }

        return agent_actions.get(agent, f"Process task: {base}")

    def get_task(self, task_id: str) -> Optional[Task]:
        """Get a task by ID"""
        return self.tasks.get(task_id)

    def update_subtask_status(
        self,
        task_id: str,
        subtask_id: str,
        status: TaskStatus,
        result: Optional[Dict[str, Any]] = None
    ) -> bool:
        """Update a subtask's status and result"""
        task = self.tasks.get(task_id)
        if not task:
            return False

        for subtask in task.subtasks:
            if subtask.id == subtask_id:
                subtask.status = status
                if result:
                    subtask.result = result
                if status == TaskStatus.COMPLETED:
                    subtask.completed_at = datetime.utcnow().isoformat()

                # Check if all subtasks are complete
                self._check_task_completion(task)
                return True

        return False

    def _check_task_completion(self, task: Task):
        """Check if a task is complete based on subtasks"""
        if not task.subtasks:
            return

        all_completed = all(
            st.status == TaskStatus.COMPLETED for st in task.subtasks
        )
        any_failed = any(
            st.status == TaskStatus.FAILED for st in task.subtasks
        )

        if any_failed:
            task.status = TaskStatus.FAILED
        elif all_completed:
            task.status = TaskStatus.COMPLETED
            task.completed_at = datetime.utcnow().isoformat()
            task.result = self._consolidate_results(task)
        else:
            task.status = TaskStatus.IN_PROGRESS

    def _consolidate_results(self, task: Task) -> Dict[str, Any]:
        """Consolidate results from all subtasks"""
        return {
            "task_id": task.id,
            "task_type": task.task_type,
            "subtask_results": {
                st.agent_type: st.result
                for st in task.subtasks
                if st.result
            },
            "completed_at": task.completed_at
        }

    def get_pending_subtasks(self, agent_type: str) -> List[SubTask]:
        """Get all pending subtasks for a specific agent type"""
        pending = []
        for task in self.tasks.values():
            for subtask in task.subtasks:
                if subtask.agent_type == agent_type and subtask.status == TaskStatus.PENDING:
                    pending.append(subtask)
        return pending

    def get_task_status(self, task_id: str) -> Optional[Dict[str, Any]]:
        """Get detailed status of a task"""
        task = self.tasks.get(task_id)
        if not task:
            return None

        return {
            "task_id": task.id,
            "description": task.description,
            "task_type": task.task_type,
            "priority": task.priority.value,
            "status": task.status.value,
            "created_at": task.created_at,
            "completed_at": task.completed_at,
            "subtasks": [
                {
                    "id": st.id,
                    "agent_type": st.agent_type,
                    "description": st.description,
                    "status": st.status.value,
                    "has_result": st.result is not None
                }
                for st in task.subtasks
            ],
            "progress": self._calculate_progress(task)
        }

    def _calculate_progress(self, task: Task) -> float:
        """Calculate task completion progress"""
        if not task.subtasks:
            return 100.0 if task.status == TaskStatus.COMPLETED else 0.0

        completed = sum(1 for st in task.subtasks if st.status == TaskStatus.COMPLETED)
        return round(completed / len(task.subtasks) * 100, 2)

    def get_all_tasks(self) -> List[Dict[str, Any]]:
        """Get summary of all tasks"""
        return [
            {
                "task_id": task.id,
                "description": task.description[:100] + "..." if len(task.description) > 100 else task.description,
                "task_type": task.task_type,
                "status": task.status.value,
                "priority": task.priority.value,
                "progress": self._calculate_progress(task)
            }
            for task in self.tasks.values()
        ]

    def prioritize_tasks(self) -> List[Task]:
        """Get tasks sorted by priority"""
        priority_order = {
            TaskPriority.CRITICAL: 0,
            TaskPriority.HIGH: 1,
            TaskPriority.MEDIUM: 2,
            TaskPriority.LOW: 3
        }

        return sorted(
            self.tasks.values(),
            key=lambda t: (priority_order[t.priority], t.created_at)
        )
