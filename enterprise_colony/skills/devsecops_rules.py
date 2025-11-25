"""
DevSecOps Rules - Security rules for DevOps pipelines
"""

from typing import Any, Dict, List


class DevSecOpsRules:
    """DevSecOps security rules and checks"""

    def __init__(self):
        self.rules = self._load_rules()

    def _load_rules(self) -> List[Dict[str, Any]]:
        """Load DevSecOps rules"""
        return [
            {
                "id": "DSO-001",
                "name": "No hardcoded secrets",
                "category": "secrets",
                "severity": "critical",
                "check": "Check for API keys, passwords, tokens in code"
            },
            {
                "id": "DSO-002",
                "name": "Dependency scanning",
                "category": "dependencies",
                "severity": "high",
                "check": "Scan dependencies for known vulnerabilities"
            },
            {
                "id": "DSO-003",
                "name": "SAST in pipeline",
                "category": "testing",
                "severity": "high",
                "check": "Static application security testing must pass"
            },
            {
                "id": "DSO-004",
                "name": "Container security",
                "category": "containers",
                "severity": "high",
                "check": "Scan container images for vulnerabilities"
            },
            {
                "id": "DSO-005",
                "name": "Least privilege",
                "category": "access",
                "severity": "medium",
                "check": "Containers run as non-root user"
            }
        ]

    def evaluate(self, context: Dict[str, Any]) -> Dict[str, Any]:
        """Evaluate DevSecOps compliance"""
        results = {
            "total_rules": len(self.rules),
            "passed": 0,
            "failed": 0,
            "failures": []
        }

        for rule in self.rules:
            # Simulated rule evaluation
            passed = self._evaluate_rule(rule, context)

            if passed:
                results["passed"] += 1
            else:
                results["failed"] += 1
                results["failures"].append({
                    "rule_id": rule["id"],
                    "name": rule["name"],
                    "severity": rule["severity"]
                })

        results["compliance_score"] = (results["passed"] / results["total_rules"]) * 100

        return results

    def _evaluate_rule(self, rule: Dict[str, Any], context: Dict[str, Any]) -> bool:
        """Evaluate a single rule"""
        # Simulated evaluation
        return context.get(rule["category"], True)
