"""
Scrum Master Agent - Agile process and sprint management specialist
"""

from typing import Any, Dict, List
from datetime import datetime, timedelta


class ScrumMasterAgent:
    """
    Scrum Master Agent

    Generates sprint backlog, detects blockers, and proposes mitigation.
    """

    def __init__(self):
        self.sprint_duration = 14  # days
        self.team_capacity = 40  # story points per sprint
        self.ceremonies = self._define_ceremonies()

    def _define_ceremonies(self) -> Dict[str, Dict[str, Any]]:
        """Define Scrum ceremonies"""
        return {
            "sprint_planning": {
                "name": "Sprint Planning",
                "duration": "4 hours (2-week sprint)",
                "participants": ["Team", "Product Owner", "Scrum Master"],
                "purpose": "Define sprint goal and select backlog items",
                "outputs": ["Sprint goal", "Sprint backlog", "Task breakdown"]
            },
            "daily_standup": {
                "name": "Daily Standup",
                "duration": "15 minutes",
                "participants": ["Development Team", "Scrum Master"],
                "purpose": "Sync on progress and blockers",
                "questions": [
                    "What did I complete yesterday?",
                    "What will I work on today?",
                    "Are there any blockers?"
                ]
            },
            "sprint_review": {
                "name": "Sprint Review",
                "duration": "2 hours",
                "participants": ["Team", "Product Owner", "Stakeholders"],
                "purpose": "Demo completed work and gather feedback",
                "outputs": ["Demo", "Stakeholder feedback", "Backlog updates"]
            },
            "sprint_retrospective": {
                "name": "Sprint Retrospective",
                "duration": "1.5 hours",
                "participants": ["Development Team", "Scrum Master"],
                "purpose": "Reflect and improve processes",
                "format": ["What went well", "What didn't", "Action items"]
            },
            "backlog_refinement": {
                "name": "Backlog Refinement",
                "duration": "1 hour (weekly)",
                "participants": ["Team", "Product Owner"],
                "purpose": "Prepare upcoming backlog items",
                "outputs": ["Refined stories", "Estimates", "Acceptance criteria"]
            }
        }

    def process(self, task_description: str) -> Dict[str, Any]:
        """Process a Scrum management task"""
        result = {
            "agent": "scrum_master",
            "task": task_description,
            "sprint_plan": {},
            "blockers": [],
            "velocity_analysis": {},
            "recommendations": [],
            "risks": []
        }

        result["sprint_plan"] = self._create_sprint_plan(task_description)
        result["blockers"] = self._identify_blockers()
        result["velocity_analysis"] = self._analyze_velocity()
        result["recommendations"] = self._generate_recommendations()
        result["risks"] = self._assess_sprint_risks()

        return result

    def _create_sprint_plan(self, description: str) -> Dict[str, Any]:
        """Create sprint plan"""
        today = datetime.utcnow()
        sprint_end = today + timedelta(days=self.sprint_duration)

        return {
            "sprint_number": 1,
            "sprint_goal": "Deliver core authentication and basic CRUD operations",
            "start_date": today.isoformat(),
            "end_date": sprint_end.isoformat(),
            "duration_days": self.sprint_duration,
            "team_capacity": self.team_capacity,
            "committed_points": 0,
            "backlog_items": [],
            "daily_schedule": self._generate_daily_schedule(today, sprint_end),
            "ceremonies_scheduled": self._schedule_ceremonies(today, sprint_end)
        }

    def _generate_daily_schedule(self, start: datetime, end: datetime) -> List[Dict[str, str]]:
        """Generate daily schedule for sprint"""
        schedule = []
        current = start

        while current <= end:
            if current.weekday() < 5:  # Monday to Friday
                schedule.append({
                    "date": current.strftime("%Y-%m-%d"),
                    "day_of_sprint": len(schedule) + 1,
                    "ceremonies": ["Daily Standup @ 9:30 AM"],
                    "focus": "Development" if current.weekday() < 4 else "Code Review & Testing"
                })
            current += timedelta(days=1)

        return schedule

    def _schedule_ceremonies(self, start: datetime, end: datetime) -> List[Dict[str, str]]:
        """Schedule sprint ceremonies"""
        ceremonies = []

        # Sprint Planning - first day
        ceremonies.append({
            "ceremony": "Sprint Planning",
            "date": start.strftime("%Y-%m-%d"),
            "time": "10:00 AM - 2:00 PM",
            "agenda": [
                "Review sprint goal",
                "Select backlog items",
                "Break down into tasks",
                "Commit to sprint"
            ]
        })

        # Backlog Refinement - mid-sprint
        mid_sprint = start + timedelta(days=self.sprint_duration // 2)
        ceremonies.append({
            "ceremony": "Backlog Refinement",
            "date": mid_sprint.strftime("%Y-%m-%d"),
            "time": "2:00 PM - 3:00 PM",
            "agenda": [
                "Review upcoming stories",
                "Estimate complexity",
                "Clarify requirements"
            ]
        })

        # Sprint Review - last day
        ceremonies.append({
            "ceremony": "Sprint Review",
            "date": end.strftime("%Y-%m-%d"),
            "time": "10:00 AM - 12:00 PM",
            "agenda": [
                "Demo completed work",
                "Gather feedback",
                "Update backlog"
            ]
        })

        # Sprint Retrospective - last day
        ceremonies.append({
            "ceremony": "Sprint Retrospective",
            "date": end.strftime("%Y-%m-%d"),
            "time": "2:00 PM - 3:30 PM",
            "agenda": [
                "What went well",
                "What could be improved",
                "Action items for next sprint"
            ]
        })

        return ceremonies

    def _identify_blockers(self) -> List[Dict[str, Any]]:
        """Identify common blockers"""
        return [
            {
                "id": "BLOCK-001",
                "type": "Technical",
                "description": "Waiting for API access credentials",
                "impact": "Cannot integrate with external service",
                "affected_stories": ["US-015", "US-016"],
                "severity": "high",
                "mitigation": "Contact vendor, use mock data temporarily",
                "owner": "Scrum Master",
                "status": "open"
            },
            {
                "id": "BLOCK-002",
                "type": "Resource",
                "description": "Database administrator unavailable",
                "impact": "Cannot optimize slow queries",
                "affected_stories": ["US-020"],
                "severity": "medium",
                "mitigation": "Schedule for next sprint or use external consultant",
                "owner": "Team Lead",
                "status": "open"
            },
            {
                "id": "BLOCK-003",
                "type": "Process",
                "description": "Pending code review from senior developer",
                "impact": "Cannot merge and deploy",
                "affected_stories": ["US-012"],
                "severity": "medium",
                "mitigation": "Pair with another senior dev, schedule dedicated review time",
                "owner": "Tech Lead",
                "status": "in_progress"
            },
            {
                "id": "BLOCK-004",
                "type": "Requirements",
                "description": "Unclear acceptance criteria for feature",
                "impact": "Cannot complete implementation",
                "affected_stories": ["US-025"],
                "severity": "high",
                "mitigation": "Emergency meeting with Product Owner",
                "owner": "Product Owner",
                "status": "open"
            }
        ]

    def _analyze_velocity(self) -> Dict[str, Any]:
        """Analyze team velocity"""
        # Simulated historical data
        past_sprints = [
            {"sprint": 1, "committed": 40, "completed": 35},
            {"sprint": 2, "committed": 38, "completed": 38},
            {"sprint": 3, "committed": 42, "completed": 36},
            {"sprint": 4, "committed": 40, "completed": 40},
            {"sprint": 5, "committed": 45, "completed": 38},
        ]

        total_completed = sum(s["completed"] for s in past_sprints)
        average_velocity = total_completed / len(past_sprints)

        return {
            "past_sprints": past_sprints,
            "average_velocity": round(average_velocity, 1),
            "velocity_trend": "stable",
            "recommended_commitment": round(average_velocity),
            "analysis": {
                "observations": [
                    "Team consistently delivers around 37-38 points",
                    "Commitment accuracy improving (last 2 sprints)",
                    "Velocity stable over last 5 sprints"
                ],
                "recommendations": [
                    "Commit to 38-40 points for next sprint",
                    "Continue current estimation approach",
                    "Monitor for burnout if velocity drops"
                ]
            }
        }

    def _generate_recommendations(self) -> List[str]:
        """Generate Scrum process recommendations"""
        return [
            "Maintain consistent sprint duration (2 weeks)",
            "Hold all ceremonies at consistent times",
            "Keep daily standups to 15 minutes max",
            "Address blockers immediately, don't wait for next standup",
            "Celebrate team wins and completed sprints",
            "Track velocity to improve planning accuracy",
            "Ensure Definition of Done is clear and followed",
            "Protect team from mid-sprint scope changes",
            "Conduct meaningful retrospectives with action items",
            "Keep sprint goals specific and achievable",
            "Maintain sustainable pace - avoid overtime",
            "Encourage team self-organization"
        ]

    def _assess_sprint_risks(self) -> List[Dict[str, str]]:
        """Assess sprint-related risks"""
        return [
            {
                "risk": "Over-commitment",
                "impact": "Incomplete sprint, team burnout",
                "severity": "medium",
                "mitigation": "Use historical velocity for planning"
            },
            {
                "risk": "Mid-sprint scope changes",
                "impact": "Sprint goal not met, team frustration",
                "severity": "high",
                "mitigation": "Protect sprint scope, defer changes to backlog"
            },
            {
                "risk": "Unidentified dependencies",
                "impact": "Blocked work, delays",
                "severity": "high",
                "mitigation": "Thorough planning, dependency mapping"
            },
            {
                "risk": "Inadequate testing time",
                "impact": "Quality issues, technical debt",
                "severity": "medium",
                "mitigation": "Include testing in story points, test early"
            },
            {
                "risk": "Team member absence",
                "impact": "Reduced capacity, knowledge gaps",
                "severity": "medium",
                "mitigation": "Cross-training, knowledge sharing, adjust commitment"
            }
        ]

    def plan_sprint(self, sprint_data: Dict[str, Any]) -> Dict[str, Any]:
        """Plan a new sprint"""
        return {
            "sprint_id": sprint_data.get("sprint_id"),
            "sprint_goal": sprint_data.get("goal"),
            "planned_date": datetime.utcnow().isoformat(),
            "team_capacity": self.team_capacity,
            "selected_stories": sprint_data.get("tasks", []),
            "success_metrics": {
                "velocity_target": self.team_capacity,
                "completion_target": "100%",
                "quality_target": "Zero critical bugs"
            },
            "risks_identified": len(self._assess_sprint_risks()),
            "ceremonies_scheduled": True
        }

    def generate_burndown_chart_data(self, sprint_days: int = 14) -> Dict[str, Any]:
        """Generate burndown chart data"""
        ideal_burndown = []
        points_per_day = self.team_capacity / sprint_days

        for day in range(sprint_days + 1):
            remaining = self.team_capacity - (points_per_day * day)
            ideal_burndown.append({
                "day": day,
                "remaining_points": round(remaining, 1)
            })

        return {
            "total_points": self.team_capacity,
            "sprint_days": sprint_days,
            "ideal_burndown": ideal_burndown,
            "note": "Actual burndown should be tracked daily during sprint"
        }

    def conduct_retrospective(self) -> Dict[str, Any]:
        """Conduct sprint retrospective"""
        return {
            "retrospective_format": "Start, Stop, Continue",
            "sections": {
                "start_doing": [
                    "Pair programming for complex features",
                    "Automated deployment to staging",
                    "Technical documentation for new features"
                ],
                "stop_doing": [
                    "Skipping code reviews for small changes",
                    "Working overtime regularly",
                    "Delaying test writing"
                ],
                "continue_doing": [
                    "Daily standups at 9:30",
                    "Mob programming sessions",
                    "Celebrating sprint completions"
                ]
            },
            "action_items": [
                {
                    "action": "Set up automated deployment",
                    "owner": "DevOps Lead",
                    "deadline": "Before next sprint"
                },
                {
                    "action": "Establish pair programming schedule",
                    "owner": "Scrum Master",
                    "deadline": "First week of next sprint"
                },
                {
                    "action": "Create documentation template",
                    "owner": "Tech Lead",
                    "deadline": "End of week"
                }
            ],
            "team_happiness": "8/10",
            "next_retrospective": (datetime.utcnow() + timedelta(days=14)).isoformat()
        }
