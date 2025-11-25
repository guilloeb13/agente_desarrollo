"""
Project Manager Agent - Project planning and risk management specialist
"""

from typing import Any, Dict, List
from datetime import datetime, timedelta


class ProjectManagerAgent:
    """
    Project Manager Agent

    Creates project plans, roadmaps, risk assessments, and manages team capacity.
    """

    def __init__(self):
        self.project_phases = self._define_project_phases()
        self.risk_matrix = self._define_risk_matrix()

    def _define_project_phases(self) -> List[Dict[str, Any]]:
        """Define standard project phases"""
        return [
            {
                "phase": "Initiation",
                "activities": [
                    "Project charter creation",
                    "Stakeholder identification",
                    "Initial scope definition",
                    "Feasibility analysis"
                ],
                "deliverables": ["Project charter", "Stakeholder register", "Initial budget"],
                "typical_duration": "1-2 weeks"
            },
            {
                "phase": "Planning",
                "activities": [
                    "Detailed requirements gathering",
                    "Work breakdown structure (WBS)",
                    "Resource planning",
                    "Risk assessment",
                    "Schedule development"
                ],
                "deliverables": ["Project plan", "Resource plan", "Risk register", "Schedule"],
                "typical_duration": "2-4 weeks"
            },
            {
                "phase": "Execution",
                "activities": [
                    "Development/Implementation",
                    "Quality assurance",
                    "Team coordination",
                    "Stakeholder communication"
                ],
                "deliverables": ["Working software", "Progress reports", "Quality metrics"],
                "typical_duration": "8-16 weeks (iterative)"
            },
            {
                "phase": "Monitoring & Control",
                "activities": [
                    "Performance tracking",
                    "Change management",
                    "Issue resolution",
                    "Status reporting"
                ],
                "deliverables": ["Status reports", "Change requests", "Updated plans"],
                "typical_duration": "Concurrent with Execution"
            },
            {
                "phase": "Closure",
                "activities": [
                    "Final deliverable handover",
                    "Documentation completion",
                    "Lessons learned",
                    "Resource release"
                ],
                "deliverables": ["Final report", "Lessons learned", "Project archive"],
                "typical_duration": "1 week"
            }
        ]

    def _define_risk_matrix(self) -> Dict[str, Any]:
        """Define risk assessment matrix"""
        return {
            "probability_scale": {
                "very_low": {"value": 1, "description": "< 10% chance"},
                "low": {"value": 2, "description": "10-30% chance"},
                "medium": {"value": 3, "description": "30-60% chance"},
                "high": {"value": 4, "description": "60-90% chance"},
                "very_high": {"value": 5, "description": "> 90% chance"}
            },
            "impact_scale": {
                "very_low": {"value": 1, "description": "Negligible impact"},
                "low": {"value": 2, "description": "Minor delay/cost"},
                "medium": {"value": 3, "description": "Moderate delay/cost"},
                "high": {"value": 4, "description": "Major delay/cost"},
                "very_high": {"value": 5, "description": "Critical failure"}
            },
            "risk_score": {
                "1-4": "Low - Monitor",
                "5-9": "Medium - Mitigation plan",
                "10-14": "High - Active management",
                "15-25": "Critical - Immediate action"
            }
        }

    def process(self, task_description: str) -> Dict[str, Any]:
        """Process a project management task"""
        result = {
            "agent": "project_manager",
            "task": task_description,
            "project_plan": {},
            "roadmap": {},
            "risk_assessment": {},
            "resource_plan": {},
            "recommendations": [],
            "risks": []
        }

        result["project_plan"] = self._create_project_plan(task_description)
        result["roadmap"] = self._create_roadmap()
        result["risk_assessment"] = self._assess_project_risks()
        result["resource_plan"] = self._plan_resources()
        result["recommendations"] = self._generate_recommendations()

        return result

    def _create_project_plan(self, description: str) -> Dict[str, Any]:
        """Create comprehensive project plan"""
        start_date = datetime.utcnow()
        end_date = start_date + timedelta(days=90)  # 3-month project

        return {
            "project_name": "Enterprise Development Project",
            "project_manager": "PM Agent",
            "start_date": start_date.isoformat(),
            "target_end_date": end_date.isoformat(),
            "duration_days": 90,
            "scope": {
                "in_scope": [
                    "Backend API development",
                    "Frontend application",
                    "Database design and implementation",
                    "DevOps setup",
                    "Security implementation"
                ],
                "out_of_scope": [
                    "Mobile applications",
                    "Third-party integrations (beyond planned)",
                    "Custom hardware"
                ]
            },
            "objectives": [
                "Deliver MVP in 12 weeks",
                "Achieve 80%+ test coverage",
                "Deploy to production with 99.9% uptime target",
                "Implement security best practices"
            },
            "milestones": self._define_milestones(start_date),
            "budget": {
                "development": "$150,000",
                "infrastructure": "$20,000",
                "tools_licenses": "$10,000",
                "contingency": "$30,000 (15%)",
                "total": "$210,000"
            },
            "success_criteria": [
                "All features from MVP completed",
                "Performance targets met (< 500ms API response)",
                "Security audit passed",
                "User acceptance testing passed",
                "Production deployment successful"
            ]
        }

    def _define_milestones(self, start_date: datetime) -> List[Dict[str, str]]:
        """Define project milestones"""
        return [
            {
                "milestone": "M1: Project Kickoff",
                "date": start_date.isoformat(),
                "deliverables": ["Project charter", "Team onboarded"]
            },
            {
                "milestone": "M2: Architecture Approved",
                "date": (start_date + timedelta(days=14)).isoformat(),
                "deliverables": ["Architecture design", "Tech stack selected"]
            },
            {
                "milestone": "M3: Development Environment Ready",
                "date": (start_date + timedelta(days=21)).isoformat(),
                "deliverables": ["CI/CD pipeline", "Dev environments", "Coding standards"]
            },
            {
                "milestone": "M4: Core Features Complete",
                "date": (start_date + timedelta(days=60)).isoformat(),
                "deliverables": ["Authentication", "Main CRUD operations", "Basic UI"]
            },
            {
                "milestone": "M5: Testing Complete",
                "date": (start_date + timedelta(days=75)).isoformat(),
                "deliverables": ["Test coverage > 80%", "Performance testing done", "Security audit"]
            },
            {
                "milestone": "M6: Production Launch",
                "date": (start_date + timedelta(days=90)).isoformat(),
                "deliverables": ["Production deployment", "Monitoring setup", "Documentation"]
            }
        ]

    def _create_roadmap(self) -> Dict[str, Any]:
        """Create product roadmap"""
        quarters = []
        start = datetime.utcnow()

        for i in range(4):
            quarter_start = start + timedelta(days=i * 90)
            quarter_end = quarter_start + timedelta(days=89)

            quarters.append({
                "quarter": f"Q{i+1}",
                "start_date": quarter_start.strftime("%Y-%m-%d"),
                "end_date": quarter_end.strftime("%Y-%m-%d"),
                "theme": ["Foundation", "Growth", "Scale", "Innovation"][i],
                "epics": self._get_quarter_epics(i),
                "resource_allocation": self._get_quarter_resources(i)
            })

        return {
            "roadmap_type": "Rolling 12-month",
            "last_updated": datetime.utcnow().isoformat(),
            "quarters": quarters
        }

    def _get_quarter_epics(self, quarter_num: int) -> List[Dict[str, str]]:
        """Get epics for a specific quarter"""
        epics_by_quarter = [
            [  # Q1
                {"epic": "User Authentication", "priority": "P0"},
                {"epic": "Core CRUD Operations", "priority": "P0"},
                {"epic": "Basic UI Framework", "priority": "P0"}
            ],
            [  # Q2
                {"epic": "Advanced Features", "priority": "P1"},
                {"epic": "Performance Optimization", "priority": "P0"},
                {"epic": "Mobile Responsive Design", "priority": "P1"}
            ],
            [  # Q3
                {"epic": "Microservices Migration", "priority": "P1"},
                {"epic": "Advanced Analytics", "priority": "P2"},
                {"epic": "Third-party Integrations", "priority": "P1"}
            ],
            [  # Q4
                {"epic": "AI/ML Features", "priority": "P2"},
                {"epic": "Enterprise Features", "priority": "P1"},
                {"epic": "International Support", "priority": "P2"}
            ]
        ]
        return epics_by_quarter[quarter_num] if quarter_num < 4 else []

    def _get_quarter_resources(self, quarter_num: int) -> Dict[str, int]:
        """Get resource allocation for quarter"""
        allocations = [
            {"developers": 5, "qa": 2, "devops": 1, "designer": 1},
            {"developers": 6, "qa": 2, "devops": 2, "designer": 1},
            {"developers": 8, "qa": 3, "devops": 2, "designer": 1},
            {"developers": 10, "qa": 4, "devops": 3, "designer": 2}
        ]
        return allocations[quarter_num] if quarter_num < 4 else {}

    def _assess_project_risks(self) -> Dict[str, Any]:
        """Assess project risks"""
        risks = [
            {
                "id": "RISK-001",
                "category": "Schedule",
                "description": "Key team members may leave mid-project",
                "probability": "medium",
                "impact": "high",
                "risk_score": 12,
                "mitigation": [
                    "Cross-train team members",
                    "Document knowledge",
                    "Maintain good team morale",
                    "Have backup resources identified"
                ],
                "contingency": "Hire contractor for critical roles",
                "owner": "Project Manager"
            },
            {
                "id": "RISK-002",
                "category": "Technical",
                "description": "Chosen technology stack may not scale as expected",
                "probability": "low",
                "impact": "high",
                "risk_score": 8,
                "mitigation": [
                    "POC for critical components",
                    "Load testing early",
                    "Architecture review by external expert"
                ],
                "contingency": "Budget for re-architecture if needed",
                "owner": "Tech Lead"
            },
            {
                "id": "RISK-003",
                "category": "Scope",
                "description": "Scope creep from stakeholder requests",
                "probability": "high",
                "impact": "medium",
                "risk_score": 12,
                "mitigation": [
                    "Formal change control process",
                    "Regular stakeholder communication",
                    "Clear scope documentation",
                    "Product owner empowerment"
                ],
                "contingency": "Extend timeline or reduce scope",
                "owner": "Product Owner"
            },
            {
                "id": "RISK-004",
                "category": "Budget",
                "description": "Infrastructure costs higher than estimated",
                "probability": "medium",
                "impact": "medium",
                "risk_score": 9,
                "mitigation": [
                    "Cost monitoring dashboard",
                    "Right-size resources",
                    "Use reserved instances",
                    "Regular cost reviews"
                ],
                "contingency": "15% contingency budget allocated",
                "owner": "Project Manager"
            },
            {
                "id": "RISK-005",
                "category": "Quality",
                "description": "Security vulnerabilities discovered late",
                "probability": "medium",
                "impact": "very_high",
                "risk_score": 15,
                "mitigation": [
                    "Security review in design phase",
                    "Automated security scanning",
                    "Penetration testing",
                    "Security-focused code reviews"
                ],
                "contingency": "Budget for security remediation sprint",
                "owner": "Security Lead"
            }
        ]

        high_risks = [r for r in risks if r["risk_score"] >= 10]
        medium_risks = [r for r in risks if 5 <= r["risk_score"] < 10]
        low_risks = [r for r in risks if r["risk_score"] < 5]

        return {
            "total_risks": len(risks),
            "risk_breakdown": {
                "critical": len([r for r in risks if r["risk_score"] >= 15]),
                "high": len([r for r in risks if 10 <= r["risk_score"] < 15]),
                "medium": len(medium_risks),
                "low": len(low_risks)
            },
            "risks": risks,
            "top_risks": sorted(risks, key=lambda x: x["risk_score"], reverse=True)[:3],
            "risk_response_plan": "Weekly risk review meetings, monthly risk register updates"
        }

    def _plan_resources(self) -> Dict[str, Any]:
        """Plan resource allocation"""
        return {
            "team_composition": {
                "backend_developers": 3,
                "frontend_developers": 2,
                "fullstack_developers": 1,
                "qa_engineers": 2,
                "devops_engineer": 1,
                "tech_lead": 1,
                "product_owner": 1,
                "scrum_master": 0.5,
                "ux_designer": 0.5
            },
            "total_fte": 12,
            "resource_calendar": {
                "holidays": ["2025-12-25", "2025-12-31"],
                "vacation_buffer": "10% capacity reduction",
                "training_days": "2 days per quarter per person"
            },
            "capacity_planning": {
                "productive_hours_per_week": 30,
                "sprint_capacity": 40,
                "velocity_target": 38
            },
            "skills_matrix": {
                "required_skills": [
                    "Java/Spring Boot",
                    "Node.js/Express",
                    "React",
                    "PostgreSQL",
                    "Docker/Kubernetes",
                    "AWS/Cloud",
                    "Security",
                    "Testing"
                ],
                "skill_gaps": ["Kubernetes advanced", "Security testing"],
                "training_plan": "Online courses + certifications"
            }
        }

    def _generate_recommendations(self) -> List[str]:
        """Generate project management recommendations"""
        return [
            "Hold weekly stakeholder status meetings",
            "Maintain detailed project documentation",
            "Track progress against milestones weekly",
            "Review and update risk register bi-weekly",
            "Conduct monthly project health checks",
            "Use project management tools (Jira, Asana, etc.)",
            "Implement earned value management for budget tracking",
            "Maintain clear communication channels",
            "Document all decisions and change requests",
            "Conduct lessons learned after each phase",
            "Monitor team morale and address issues promptly",
            "Maintain 15-20% contingency buffer"
        ]

    def calculate_schedule_variance(
        self,
        planned_value: float,
        earned_value: float
    ) -> Dict[str, Any]:
        """Calculate schedule variance (Earned Value Management)"""
        schedule_variance = earned_value - planned_value
        schedule_performance_index = earned_value / planned_value if planned_value > 0 else 0

        return {
            "planned_value": planned_value,
            "earned_value": earned_value,
            "schedule_variance": schedule_variance,
            "schedule_performance_index": round(schedule_performance_index, 2),
            "status": "ahead" if schedule_variance > 0 else "behind" if schedule_variance < 0 else "on_track",
            "interpretation": self._interpret_spi(schedule_performance_index)
        }

    def _interpret_spi(self, spi: float) -> str:
        """Interpret Schedule Performance Index"""
        if spi > 1.1:
            return "Significantly ahead of schedule"
        elif spi > 1.0:
            return "Slightly ahead of schedule"
        elif spi == 1.0:
            return "Exactly on schedule"
        elif spi >= 0.9:
            return "Slightly behind schedule"
        else:
            return "Significantly behind schedule - corrective action needed"

    def generate_status_report(self) -> Dict[str, Any]:
        """Generate weekly status report"""
        return {
            "report_week": datetime.utcnow().strftime("%Y-W%W"),
            "overall_status": "green",
            "summary": {
                "accomplishments": [
                    "Completed authentication module",
                    "Deployed to staging environment",
                    "Completed security review"
                ],
                "planned_next_week": [
                    "Implement user management",
                    "Start performance testing",
                    "Begin API documentation"
                ],
                "blockers": [
                    "Waiting for design assets from UX team"
                ]
            },
            "schedule_status": "On track",
            "budget_status": "Within budget (85% spent, 90% complete)",
            "risks": "3 active risks, all under control",
            "issues": "2 open issues, both in progress",
            "team_health": "Good - morale high, no concerns",
            "next_milestone": "M4: Core Features Complete in 2 weeks"
        }
