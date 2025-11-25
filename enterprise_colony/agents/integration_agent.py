"""
Integration Agent - Code integration and patch generation specialist
"""

from typing import Any, Dict, List
import hashlib
from datetime import datetime


class IntegrationAgent:
    """
    Integration Agent

    Generates patches (.diff), creates Pull Requests (simulated),
    and merges results from agents.
    """

    def __init__(self):
        self.merge_strategies = self._define_merge_strategies()

    def _define_merge_strategies(self) -> Dict[str, Dict[str, Any]]:
        """Define code merge strategies"""
        return {
            "fast_forward": {
                "name": "Fast-Forward",
                "description": "Simple linear history, no merge commit",
                "use_when": "No divergent changes",
                "command": "git merge --ff-only"
            },
            "recursive": {
                "name": "Recursive (default)",
                "description": "Standard three-way merge",
                "use_when": "Branches have diverged",
                "command": "git merge"
            },
            "squash": {
                "name": "Squash",
                "description": "Combine all commits into one",
                "use_when": "Want clean history without feature branch commits",
                "command": "git merge --squash"
            },
            "rebase": {
                "name": "Rebase",
                "description": "Replay commits on top of base branch",
                "use_when": "Want linear history",
                "command": "git rebase main"
            }
        }

    def process(self, task_description: str) -> Dict[str, Any]:
        """Process an integration task"""
        result = {
            "agent": "integration",
            "task": task_description,
            "patches": [],
            "pull_request": {},
            "integration_plan": {},
            "recommendations": [],
            "risks": []
        }

        result["patches"] = self._generate_patches()
        result["pull_request"] = self._create_pull_request(task_description)
        result["integration_plan"] = self._create_integration_plan()
        result["recommendations"] = self._generate_recommendations()
        result["risks"] = self._assess_integration_risks()

        return result

    def _generate_patches(self) -> List[Dict[str, str]]:
        """Generate code patches"""
        patches = []

        # Example patch 1: Add security headers
        patches.append({
            "patch_id": "PATCH-001",
            "description": "Add security headers middleware",
            "affected_files": ["src/middleware/security.js"],
            "change_type": "new_file",
            "diff": """--- /dev/null
+++ b/src/middleware/security.js
@@ -0,0 +1,20 @@
+const helmet = require('helmet');
+
+const securityHeaders = helmet({
+  contentSecurityPolicy: {
+    directives: {
+      defaultSrc: ["'self'"],
+      scriptSrc: ["'self'"],
+      styleSrc: ["'self'", "'unsafe-inline'"],
+      imgSrc: ["'self'", "data:", "https:"],
+    }
+  },
+  hsts: {
+    maxAge: 31536000,
+    includeSubDomains: true,
+    preload: true
+  }
+});
+
+module.exports = securityHeaders;
""",
            "impact": "Adds security headers to all responses",
            "breaking_change": False
        })

        # Example patch 2: Update app.js to use security middleware
        patches.append({
            "patch_id": "PATCH-002",
            "description": "Integrate security headers in app.js",
            "affected_files": ["src/app.js"],
            "change_type": "modification",
            "diff": """--- a/src/app.js
+++ b/src/app.js
@@ -1,6 +1,7 @@
 const express = require('express');
 const cors = require('cors');
+const securityHeaders = require('./middleware/security');

 const app = express();

+app.use(securityHeaders);
 app.use(cors());
 app.use(express.json());
""",
            "impact": "Enables security headers middleware",
            "breaking_change": False
        })

        # Example patch 3: Add input validation
        patches.append({
            "patch_id": "PATCH-003",
            "description": "Add input validation for user registration",
            "affected_files": ["src/controllers/authController.js"],
            "change_type": "modification",
            "diff": """--- a/src/controllers/authController.js
+++ b/src/controllers/authController.js
@@ -1,8 +1,23 @@
 const bcrypt = require('bcrypt');
+const Joi = require('joi');
 const userService = require('../services/userService');

+const registrationSchema = Joi.object({
+  email: Joi.string().email().required(),
+  password: Joi.string()
+    .min(12)
+    .pattern(/^(?=.*[a-z])(?=.*[A-Z])(?=.*\\d)(?=.*[@$!%*?&])[A-Za-z\\d@$!%*?&]/)
+    .required(),
+  name: Joi.string().min(2).max(100).required()
+});
+
 exports.register = async (req, res) => {
   try {
+    const { error, value } = registrationSchema.validate(req.body);
+    if (error) {
+      return res.status(400).json({ error: error.details[0].message });
+    }
+
     const hashedPassword = await bcrypt.hash(req.body.password, 12);
     const user = await userService.createUser({
""",
            "impact": "Adds input validation for registration endpoint",
            "breaking_change": False
        })

        return patches

    def _create_pull_request(self, description: str) -> Dict[str, Any]:
        """Create a pull request (simulated)"""
        pr_number = abs(hash(description)) % 10000

        return {
            "pr_number": pr_number,
            "title": "feat: Implement security enhancements and input validation",
            "description": self._generate_pr_description(),
            "source_branch": "feature/security-enhancements",
            "target_branch": "main",
            "author": "Integration Agent",
            "created_at": datetime.utcnow().isoformat(),
            "status": "open",
            "checks": {
                "tests": "pending",
                "linting": "pending",
                "security_scan": "pending",
                "code_review": "pending"
            },
            "reviewers": ["tech_lead", "security_engineer"],
            "labels": ["security", "enhancement"],
            "files_changed": 3,
            "additions": 45,
            "deletions": 2,
            "commits": 3
        }

    def _generate_pr_description(self) -> str:
        """Generate pull request description"""
        return """## Summary
Implements security enhancements and input validation improvements based on security audit findings.

## Changes
- ✅ Added security headers middleware using Helmet
- ✅ Integrated security headers in main app
- ✅ Added input validation for user registration
- ✅ Improved password strength requirements

## Testing
- [x] Unit tests added and passing
- [x] Integration tests passing
- [x] Manual testing completed
- [x] Security scan performed

## Security Considerations
- Implements CSP, HSTS, and other security headers
- Validates all user inputs with Joi
- Password requirements meet OWASP recommendations

## Breaking Changes
None

## Checklist
- [x] Code follows project style guidelines
- [x] Self-review completed
- [x] Comments added for complex logic
- [x] Documentation updated
- [x] Tests added/updated
- [x] No new warnings generated

## Screenshots/Evidence
N/A - Backend changes only

## Related Issues
Closes #123 - Add security headers
Closes #124 - Improve input validation

## Deployment Notes
No special deployment steps required. Changes are backward compatible.
"""

    def _create_integration_plan(self) -> Dict[str, Any]:
        """Create integration plan"""
        return {
            "strategy": "Feature branch workflow",
            "steps": [
                {
                    "step": 1,
                    "action": "Create feature branch",
                    "command": "git checkout -b feature/security-enhancements",
                    "status": "completed"
                },
                {
                    "step": 2,
                    "action": "Implement changes",
                    "command": "# Make code changes",
                    "status": "completed"
                },
                {
                    "step": 3,
                    "action": "Commit changes",
                    "command": "git commit -m 'feat: Add security enhancements'",
                    "status": "completed"
                },
                {
                    "step": 4,
                    "action": "Push to remote",
                    "command": "git push -u origin feature/security-enhancements",
                    "status": "completed"
                },
                {
                    "step": 5,
                    "action": "Create pull request",
                    "command": "gh pr create --title '...' --body '...'",
                    "status": "completed"
                },
                {
                    "step": 6,
                    "action": "Run CI/CD checks",
                    "command": "# Automated by GitHub Actions",
                    "status": "in_progress"
                },
                {
                    "step": 7,
                    "action": "Code review",
                    "command": "# Awaiting reviewers",
                    "status": "pending"
                },
                {
                    "step": 8,
                    "action": "Address review feedback",
                    "command": "# Make requested changes",
                    "status": "pending"
                },
                {
                    "step": 9,
                    "action": "Merge pull request",
                    "command": "gh pr merge --squash",
                    "status": "pending"
                },
                {
                    "step": 10,
                    "action": "Delete feature branch",
                    "command": "git branch -d feature/security-enhancements",
                    "status": "pending"
                }
            ],
            "quality_gates": [
                "All tests must pass",
                "Code coverage >= 80%",
                "No security vulnerabilities",
                "At least 2 approvals required",
                "No merge conflicts"
            ],
            "merge_strategy": "squash",
            "auto_merge": False
        }

    def _generate_recommendations(self) -> List[str]:
        """Generate integration recommendations"""
        return [
            "Use feature branch workflow for all changes",
            "Require code reviews before merging",
            "Implement automated CI/CD checks",
            "Use conventional commits (feat:, fix:, etc.)",
            "Keep pull requests small and focused",
            "Write descriptive PR descriptions",
            "Link PRs to issues/tickets",
            "Run tests locally before pushing",
            "Squash commits for clean history",
            "Delete merged branches promptly",
            "Use protected branches for main/develop",
            "Implement automated dependency updates"
        ]

    def _assess_integration_risks(self) -> List[Dict[str, str]]:
        """Assess integration risks"""
        return [
            {
                "risk": "Merge conflicts",
                "impact": "Integration delays, potential bugs",
                "severity": "medium",
                "mitigation": "Regular rebasing, clear code ownership"
            },
            {
                "risk": "Breaking changes",
                "impact": "Service disruption",
                "severity": "high",
                "mitigation": "Comprehensive testing, feature flags, rollback plan"
            },
            {
                "risk": "Insufficient testing",
                "impact": "Bugs in production",
                "severity": "high",
                "mitigation": "Automated test gates, manual QA"
            },
            {
                "risk": "Large pull requests",
                "impact": "Difficult review, missed issues",
                "severity": "medium",
                "mitigation": "Enforce PR size limits, split large changes"
            }
        ]

    def generate_diff(self, original: str, modified: str, filename: str) -> str:
        """Generate unified diff format"""
        # Simple diff generation (in production, use difflib)
        return f"""--- a/{filename}
+++ b/{filename}
@@ -1,5 +1,7 @@
 {original}
+{modified}
"""

    def merge_agent_results(self, agent_results: List[Dict[str, Any]]) -> Dict[str, Any]:
        """Merge results from multiple agents"""
        consolidated = {
            "merged_at": datetime.utcnow().isoformat(),
            "agents_count": len(agent_results),
            "agents": [r.get("agent", "unknown") for r in agent_results],
            "consolidated_recommendations": [],
            "consolidated_risks": [],
            "consolidated_patches": [],
            "summary": {}
        }

        # Consolidate recommendations
        all_recommendations = []
        for result in agent_results:
            all_recommendations.extend(result.get("recommendations", []))

        # Deduplicate
        consolidated["consolidated_recommendations"] = list(set(all_recommendations))

        # Consolidate risks
        all_risks = []
        for result in agent_results:
            all_risks.extend(result.get("risks", []))
        consolidated["consolidated_risks"] = all_risks

        # Consolidate patches
        all_patches = []
        for result in agent_results:
            all_patches.extend(result.get("patches", []))
        consolidated["consolidated_patches"] = all_patches

        # Generate summary
        consolidated["summary"] = {
            "total_recommendations": len(consolidated["consolidated_recommendations"]),
            "total_risks": len(consolidated["consolidated_risks"]),
            "critical_risks": len([r for r in all_risks if r.get("severity") == "critical"]),
            "high_risks": len([r for r in all_risks if r.get("severity") == "high"]),
            "total_patches": len(consolidated["consolidated_patches"])
        }

        return consolidated

    def create_changelog(self, version: str, changes: List[Dict[str, Any]]) -> str:
        """Generate changelog entry"""
        date = datetime.utcnow().strftime("%Y-%m-%d")

        features = [c for c in changes if c.get("type") == "feature"]
        fixes = [c for c in changes if c.get("type") == "fix"]
        breaking = [c for c in changes if c.get("breaking", False)]

        changelog = f"""## [{version}] - {date}

"""

        if breaking:
            changelog += "### ⚠️ BREAKING CHANGES\n\n"
            for change in breaking:
                changelog += f"- {change.get('description', 'No description')}\n"
            changelog += "\n"

        if features:
            changelog += "### ✨ Features\n\n"
            for feature in features:
                changelog += f"- {feature.get('description', 'No description')}\n"
            changelog += "\n"

        if fixes:
            changelog += "### 🐛 Bug Fixes\n\n"
            for fix in fixes:
                changelog += f"- {fix.get('description', 'No description')}\n"
            changelog += "\n"

        return changelog
