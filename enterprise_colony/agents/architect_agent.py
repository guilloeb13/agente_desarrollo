"""
Architect Agent - System architecture and design specialist
"""

from typing import Any, Dict, List, Optional
from dataclasses import dataclass
from enum import Enum


class ArchitecturePattern(str, Enum):
    MICROSERVICES = "microservices"
    MONOLITHIC = "monolithic"
    LAYERED = "layered"
    EVENT_DRIVEN = "event_driven"
    HEXAGONAL = "hexagonal"
    CQRS = "cqrs"


@dataclass
class ArchitectureDecision:
    """Architecture Decision Record"""
    id: str
    title: str
    context: str
    decision: str
    consequences: List[str]
    status: str = "proposed"


class ArchitectAgent:
    """
    Architect Agent

    Designs complete solutions for Java, PERN, and microservices.
    Defines patterns, dependencies, diagrams, and integration.
    """

    def __init__(self):
        self.decisions: List[ArchitectureDecision] = []
        self.patterns = {
            "java_spring": ["layered", "hexagonal", "ddd"],
            "pern": ["mvc", "component_based", "flux"],
            "microservices": ["api_gateway", "service_mesh", "event_sourcing"]
        }

    def process(self, task_description: str) -> Dict[str, Any]:
        """Process an architecture-related task"""
        result = {
            "agent": "architect",
            "task": task_description,
            "analysis": {},
            "recommendations": [],
            "risks": [],
            "patterns": [],
            "dependencies": []
        }

        # Analyze task for architecture needs
        if "microservicio" in task_description.lower() or "microservice" in task_description.lower():
            result["analysis"] = self._analyze_microservices(task_description)
            result["patterns"] = self._recommend_microservices_patterns()

        elif "java" in task_description.lower() or "spring" in task_description.lower():
            result["analysis"] = self._analyze_java_architecture(task_description)
            result["patterns"] = self._recommend_java_patterns()

        elif "pern" in task_description.lower() or "react" in task_description.lower():
            result["analysis"] = self._analyze_pern_architecture(task_description)
            result["patterns"] = self._recommend_pern_patterns()

        else:
            result["analysis"] = self._general_architecture_analysis(task_description)
            result["patterns"] = self._recommend_general_patterns()

        # Add common recommendations
        result["recommendations"] = self._generate_recommendations(result["analysis"])
        result["risks"] = self._identify_risks(result["analysis"])
        result["dependencies"] = self._identify_dependencies(task_description)

        return result

    def _analyze_microservices(self, description: str) -> Dict[str, Any]:
        """Analyze microservices architecture needs"""
        return {
            "type": "microservices",
            "components": [
                {"name": "API Gateway", "purpose": "Single entry point, routing, auth"},
                {"name": "Service Discovery", "purpose": "Dynamic service registration"},
                {"name": "Config Server", "purpose": "Centralized configuration"},
                {"name": "Circuit Breaker", "purpose": "Fault tolerance"},
                {"name": "Message Broker", "purpose": "Async communication"}
            ],
            "communication": {
                "sync": ["REST", "gRPC"],
                "async": ["RabbitMQ", "Kafka", "Redis Pub/Sub"]
            },
            "data_strategy": "Database per service with eventual consistency",
            "deployment": "Containerized with Kubernetes orchestration"
        }

    def _analyze_java_architecture(self, description: str) -> Dict[str, Any]:
        """Analyze Java/Spring Boot architecture"""
        return {
            "type": "java_spring",
            "layers": [
                {"name": "Controller", "responsibility": "HTTP handling, validation"},
                {"name": "Service", "responsibility": "Business logic"},
                {"name": "Repository", "responsibility": "Data access"},
                {"name": "Entity", "responsibility": "Domain models"}
            ],
            "recommended_stack": {
                "framework": "Spring Boot 3.x",
                "orm": "Spring Data JPA / Hibernate",
                "security": "Spring Security with JWT",
                "api_docs": "SpringDoc OpenAPI",
                "testing": "JUnit 5 + Mockito"
            },
            "best_practices": [
                "Use constructor injection",
                "Apply SOLID principles",
                "Implement DTOs for API contracts",
                "Use validation annotations",
                "Handle exceptions globally"
            ]
        }

    def _analyze_pern_architecture(self, description: str) -> Dict[str, Any]:
        """Analyze PERN stack architecture"""
        return {
            "type": "pern_stack",
            "layers": {
                "frontend": {
                    "framework": "React 18+",
                    "state": "Redux Toolkit / Zustand",
                    "routing": "React Router v6",
                    "styling": "Tailwind CSS / Styled Components"
                },
                "backend": {
                    "runtime": "Node.js 20 LTS",
                    "framework": "Express.js",
                    "orm": "Prisma / Sequelize",
                    "validation": "Joi / Zod"
                },
                "database": {
                    "type": "PostgreSQL 15+",
                    "features": ["JSONB", "Full-text search", "Partitioning"]
                }
            },
            "api_design": "RESTful with OpenAPI specification",
            "authentication": "JWT with refresh tokens"
        }

    def _general_architecture_analysis(self, description: str) -> Dict[str, Any]:
        """General architecture analysis"""
        return {
            "type": "general",
            "principles": [
                "Separation of concerns",
                "Single responsibility",
                "Dependency inversion",
                "Interface segregation"
            ],
            "considerations": [
                "Scalability requirements",
                "Performance targets",
                "Security constraints",
                "Integration needs"
            ]
        }

    def _recommend_microservices_patterns(self) -> List[Dict[str, str]]:
        """Recommend patterns for microservices"""
        return [
            {"pattern": "API Gateway", "use": "Entry point, cross-cutting concerns"},
            {"pattern": "Circuit Breaker", "use": "Prevent cascade failures"},
            {"pattern": "Saga", "use": "Distributed transactions"},
            {"pattern": "Event Sourcing", "use": "Audit trail, temporal queries"},
            {"pattern": "CQRS", "use": "Separate read/write models"}
        ]

    def _recommend_java_patterns(self) -> List[Dict[str, str]]:
        """Recommend patterns for Java projects"""
        return [
            {"pattern": "Repository", "use": "Data access abstraction"},
            {"pattern": "Service Layer", "use": "Business logic encapsulation"},
            {"pattern": "DTO", "use": "API contract definition"},
            {"pattern": "Builder", "use": "Complex object construction"},
            {"pattern": "Strategy", "use": "Interchangeable algorithms"}
        ]

    def _recommend_pern_patterns(self) -> List[Dict[str, str]]:
        """Recommend patterns for PERN stack"""
        return [
            {"pattern": "Container/Presentational", "use": "React component separation"},
            {"pattern": "Custom Hooks", "use": "Reusable stateful logic"},
            {"pattern": "Middleware", "use": "Express request pipeline"},
            {"pattern": "Repository", "use": "Database abstraction"},
            {"pattern": "Module", "use": "Feature-based organization"}
        ]

    def _recommend_general_patterns(self) -> List[Dict[str, str]]:
        """Recommend general patterns"""
        return [
            {"pattern": "Layered Architecture", "use": "Separation of concerns"},
            {"pattern": "Dependency Injection", "use": "Loose coupling"},
            {"pattern": "Factory", "use": "Object creation abstraction"},
            {"pattern": "Observer", "use": "Event handling"},
            {"pattern": "Facade", "use": "Simplified interface"}
        ]

    def _generate_recommendations(self, analysis: Dict[str, Any]) -> List[str]:
        """Generate architecture recommendations"""
        recommendations = [
            "Document all architecture decisions using ADRs",
            "Create C4 diagrams for system visualization",
            "Define clear boundaries between components",
            "Establish API contracts before implementation",
            "Plan for horizontal scalability from the start"
        ]

        if analysis.get("type") == "microservices":
            recommendations.extend([
                "Implement centralized logging and tracing",
                "Use contract testing between services",
                "Define SLAs for inter-service communication"
            ])

        return recommendations

    def _identify_risks(self, analysis: Dict[str, Any]) -> List[Dict[str, str]]:
        """Identify architectural risks"""
        risks = [
            {
                "risk": "Technical debt accumulation",
                "mitigation": "Regular refactoring sprints",
                "severity": "medium"
            },
            {
                "risk": "Over-engineering",
                "mitigation": "Start simple, evolve as needed",
                "severity": "medium"
            }
        ]

        if analysis.get("type") == "microservices":
            risks.extend([
                {
                    "risk": "Distributed system complexity",
                    "mitigation": "Strong observability and documentation",
                    "severity": "high"
                },
                {
                    "risk": "Data consistency challenges",
                    "mitigation": "Implement saga pattern carefully",
                    "severity": "high"
                }
            ])

        return risks

    def _identify_dependencies(self, description: str) -> List[Dict[str, Any]]:
        """Identify required dependencies"""
        deps = []

        if "java" in description.lower():
            deps.extend([
                {"name": "spring-boot-starter-web", "type": "maven", "version": "3.2.x"},
                {"name": "spring-boot-starter-data-jpa", "type": "maven", "version": "3.2.x"},
                {"name": "postgresql", "type": "maven", "version": "42.x"}
            ])

        if "node" in description.lower() or "express" in description.lower():
            deps.extend([
                {"name": "express", "type": "npm", "version": "^4.18"},
                {"name": "pg", "type": "npm", "version": "^8.11"},
                {"name": "prisma", "type": "npm", "version": "^5.x"}
            ])

        if "react" in description.lower():
            deps.extend([
                {"name": "react", "type": "npm", "version": "^18.2"},
                {"name": "react-router-dom", "type": "npm", "version": "^6.x"},
                {"name": "@reduxjs/toolkit", "type": "npm", "version": "^2.x"}
            ])

        return deps

    def create_adr(
        self,
        title: str,
        context: str,
        decision: str,
        consequences: List[str]
    ) -> ArchitectureDecision:
        """Create an Architecture Decision Record"""
        adr = ArchitectureDecision(
            id=f"ADR-{len(self.decisions) + 1:03d}",
            title=title,
            context=context,
            decision=decision,
            consequences=consequences
        )
        self.decisions.append(adr)
        return adr

    def generate_diagram_spec(self, system_name: str, components: List[str]) -> Dict[str, Any]:
        """Generate a C4 diagram specification"""
        return {
            "type": "c4_container",
            "system": system_name,
            "containers": [
                {"name": comp, "technology": "TBD", "description": f"{comp} component"}
                for comp in components
            ],
            "relationships": [],
            "note": "Complete with actual technologies and relationships"
        }
