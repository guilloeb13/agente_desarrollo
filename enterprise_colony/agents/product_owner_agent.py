"""
Product Owner Agent - Product management and requirements specialist
"""

from typing import Any, Dict, List
from datetime import datetime


class ProductOwnerAgent:
    """
    Product Owner Agent

    Interprets requirements and generates refined user stories.
    """

    def __init__(self):
        self.story_template = self._load_story_template()
        self.acceptance_criteria_patterns = self._load_acceptance_patterns()

    def _load_story_template(self) -> Dict[str, str]:
        """Load user story template"""
        return {
            "format": "As a [user type], I want [goal] so that [benefit]",
            "sections": ["Description", "Acceptance Criteria", "Technical Notes", "Definition of Done"]
        }

    def _load_acceptance_patterns(self) -> List[str]:
        """Load acceptance criteria patterns"""
        return [
            "Given [context], When [action], Then [outcome]",
            "The system should [requirement]",
            "The user can [capability]"
        ]

    def process(self, task_description: str) -> Dict[str, Any]:
        """Process a product management task"""
        result = {
            "agent": "product_owner",
            "task": task_description,
            "user_stories": [],
            "acceptance_criteria": [],
            "priorities": {},
            "recommendations": [],
            "risks": []
        }

        result["user_stories"] = self._generate_user_stories(task_description)
        result["acceptance_criteria"] = self._generate_acceptance_criteria(task_description)
        result["priorities"] = self._prioritize_stories(result["user_stories"])
        result["recommendations"] = self._generate_recommendations()
        result["risks"] = self._assess_product_risks()

        return result

    def _generate_user_stories(self, description: str) -> List[Dict[str, Any]]:
        """Generate user stories from requirements"""
        stories = []

        # Authentication stories
        if "auth" in description.lower() or "login" in description.lower():
            stories.extend([
                {
                    "id": "US-001",
                    "title": "User Registration",
                    "story": "As a new user, I want to create an account so that I can access the system",
                    "acceptance_criteria": [
                        "Given I am on the registration page, When I enter valid credentials, Then my account is created",
                        "The system validates email format",
                        "The system requires password strength: 12+ chars, mixed case, numbers, special chars",
                        "The system sends verification email"
                    ],
                    "priority": "high",
                    "story_points": 5,
                    "dependencies": [],
                    "technical_notes": "Use bcrypt for password hashing, JWT for tokens"
                },
                {
                    "id": "US-002",
                    "title": "User Login",
                    "story": "As a registered user, I want to log in so that I can access my account",
                    "acceptance_criteria": [
                        "Given I have an account, When I enter correct credentials, Then I am logged in",
                        "The system implements rate limiting (5 attempts per 15 min)",
                        "The system supports MFA (optional)",
                        "The system creates secure session"
                    ],
                    "priority": "high",
                    "story_points": 5,
                    "dependencies": ["US-001"],
                    "technical_notes": "Implement JWT with refresh tokens"
                },
                {
                    "id": "US-003",
                    "title": "Password Reset",
                    "story": "As a user, I want to reset my password so that I can recover my account",
                    "acceptance_criteria": [
                        "Given I forgot my password, When I request reset, Then I receive email with reset link",
                        "The reset link expires after 1 hour",
                        "The system invalidates old passwords",
                        "The user can set new password meeting requirements"
                    ],
                    "priority": "medium",
                    "story_points": 3,
                    "dependencies": ["US-001"],
                    "technical_notes": "Generate secure token, store hash in database"
                }
            ])

        # API / CRUD stories
        if "api" in description.lower() or "crud" in description.lower():
            stories.extend([
                {
                    "id": "US-010",
                    "title": "Create Resource",
                    "story": "As a user, I want to create a new resource so that I can store my data",
                    "acceptance_criteria": [
                        "Given I am authenticated, When I submit valid data, Then the resource is created",
                        "The system validates all required fields",
                        "The system returns 201 Created with resource location",
                        "The system prevents duplicate creation"
                    ],
                    "priority": "high",
                    "story_points": 3,
                    "dependencies": [],
                    "technical_notes": "RESTful API, input validation, idempotency key"
                },
                {
                    "id": "US-011",
                    "title": "List Resources",
                    "story": "As a user, I want to view my resources so that I can manage them",
                    "acceptance_criteria": [
                        "Given I am authenticated, When I request resources, Then I see my resources",
                        "The system implements pagination (20 items per page)",
                        "The system supports filtering and sorting",
                        "The system returns only resources I own"
                    ],
                    "priority": "high",
                    "story_points": 5,
                    "dependencies": ["US-010"],
                    "technical_notes": "Implement pagination, RBAC for authorization"
                }
            ])

        # Default story if none generated
        if not stories:
            stories.append({
                "id": "US-999",
                "title": "General Feature Implementation",
                "story": f"As a user, I want {description} so that I can achieve my goals",
                "acceptance_criteria": [
                    "The feature meets the described requirements",
                    "The feature is tested and secure",
                    "The feature is documented"
                ],
                "priority": "medium",
                "story_points": 8,
                "dependencies": [],
                "technical_notes": "To be refined during planning"
            })

        return stories

    def _generate_acceptance_criteria(self, description: str) -> List[Dict[str, Any]]:
        """Generate detailed acceptance criteria"""
        criteria = []

        # Functional criteria
        criteria.extend([
            {
                "category": "Functional",
                "criteria": [
                    "All required features are implemented and working",
                    "Happy path works as expected",
                    "Edge cases are handled properly",
                    "Error messages are clear and helpful"
                ]
            },
            {
                "category": "Security",
                "criteria": [
                    "Input validation is implemented",
                    "Authentication/Authorization checks are in place",
                    "Sensitive data is protected",
                    "Security best practices are followed"
                ]
            },
            {
                "category": "Performance",
                "criteria": [
                    "API responses are under 500ms (p95)",
                    "Database queries are optimized",
                    "Caching is implemented where appropriate",
                    "System handles expected load"
                ]
            },
            {
                "category": "Quality",
                "criteria": [
                    "Code review is completed",
                    "Unit tests are written (>80% coverage)",
                    "Integration tests pass",
                    "No critical bugs remain"
                ]
            },
            {
                "category": "Documentation",
                "criteria": [
                    "API documentation is updated",
                    "README is current",
                    "Inline code comments for complex logic",
                    "User documentation if needed"
                ]
            }
        ])

        return criteria

    def _prioritize_stories(self, stories: List[Dict[str, Any]]) -> Dict[str, Any]:
        """Prioritize user stories"""
        if not stories:
            return {}

        # Categorize by priority
        priorities = {
            "must_have": [],
            "should_have": [],
            "could_have": [],
            "wont_have": []
        }

        for story in stories:
            priority = story.get("priority", "medium")
            if priority == "high":
                priorities["must_have"].append(story["id"])
            elif priority == "medium":
                priorities["should_have"].append(story["id"])
            else:
                priorities["could_have"].append(story["id"])

        return {
            "framework": "MoSCoW",
            "priorities": priorities,
            "backlog_order": [story["id"] for story in sorted(
                stories,
                key=lambda s: (
                    {"high": 0, "medium": 1, "low": 2}.get(s.get("priority", "medium"), 3),
                    s.get("story_points", 0)
                )
            )]
        }

    def _generate_recommendations(self) -> List[str]:
        """Generate product management recommendations"""
        return [
            "Maintain a well-groomed product backlog",
            "Conduct regular backlog refinement sessions",
            "Use story points for estimation (Fibonacci scale)",
            "Define clear acceptance criteria for all stories",
            "Prioritize based on business value and dependencies",
            "Involve stakeholders in backlog prioritization",
            "Keep stories small and deliverable within one sprint",
            "Document assumptions and dependencies",
            "Gather user feedback continuously",
            "Track and analyze product metrics"
        ]

    def _assess_product_risks(self) -> List[Dict[str, str]]:
        """Assess product-related risks"""
        return [
            {
                "risk": "Unclear requirements",
                "impact": "Rework, delays, wrong features built",
                "severity": "high",
                "mitigation": "Detailed user stories with acceptance criteria"
            },
            {
                "risk": "Scope creep",
                "impact": "Delayed delivery, budget overruns",
                "severity": "medium",
                "mitigation": "Strict change control, prioritization framework"
            },
            {
                "risk": "Missing stakeholder input",
                "impact": "Features don't meet user needs",
                "severity": "high",
                "mitigation": "Regular stakeholder reviews and user testing"
            },
            {
                "risk": "Technical debt accumulation",
                "impact": "Slower feature development over time",
                "severity": "medium",
                "mitigation": "Allocate time for refactoring in each sprint"
            }
        ]

    def refine_story(self, story_id: str, feedback: str) -> Dict[str, Any]:
        """Refine a user story based on feedback"""
        return {
            "story_id": story_id,
            "refinement_date": datetime.utcnow().isoformat(),
            "feedback_received": feedback,
            "changes_made": [
                "Clarified acceptance criteria",
                "Added technical notes",
                "Adjusted story points",
                "Updated dependencies"
            ],
            "status": "refined",
            "ready_for_sprint": True
        }

    def create_product_roadmap(self, quarters: int = 4) -> Dict[str, Any]:
        """Create product roadmap"""
        return {
            "roadmap_horizon": f"{quarters} quarters",
            "quarters": [
                {
                    "quarter": "Q1",
                    "theme": "Foundation & MVP",
                    "objectives": [
                        "Launch core authentication",
                        "Basic CRUD operations",
                        "Initial user onboarding"
                    ],
                    "key_results": [
                        "100 active users",
                        "Core features deployed",
                        "< 1% error rate"
                    ]
                },
                {
                    "quarter": "Q2",
                    "theme": "Growth & Enhancement",
                    "objectives": [
                        "Advanced features",
                        "Performance optimization",
                        "Mobile support"
                    ],
                    "key_results": [
                        "1000 active users",
                        "API response < 200ms",
                        "Mobile app launched"
                    ]
                },
                {
                    "quarter": "Q3",
                    "theme": "Scale & Reliability",
                    "objectives": [
                        "Infrastructure scaling",
                        "Advanced analytics",
                        "Integrations"
                    ],
                    "key_results": [
                        "10,000 active users",
                        "99.9% uptime",
                        "5 integrations live"
                    ]
                },
                {
                    "quarter": "Q4",
                    "theme": "Innovation & Expansion",
                    "objectives": [
                        "AI/ML features",
                        "Enterprise features",
                        "International expansion"
                    ],
                    "key_results": [
                        "50,000 active users",
                        "10 enterprise clients",
                        "3 new markets"
                    ]
                }
            ][:quarters]
        }
