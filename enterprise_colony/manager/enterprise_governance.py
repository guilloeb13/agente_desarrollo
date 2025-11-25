"""
Enterprise Governance - Rules, Policies and Compliance Management
"""

from typing import Any, Dict, List, Optional
from dataclasses import dataclass
from enum import Enum
from datetime import datetime


class RiskLevel(str, Enum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    CRITICAL = "critical"


class ComplianceFramework(str, Enum):
    OWASP = "owasp"
    ISO_27001 = "iso_27001"
    MITRE_ATTACK = "mitre_attack"
    GDPR = "gdpr"
    SOC2 = "soc2"
    PCI_DSS = "pci_dss"


@dataclass
class GovernanceRule:
    """Single governance rule"""
    id: str
    name: str
    description: str
    framework: ComplianceFramework
    severity: RiskLevel
    check_function: str
    remediation: str
    enabled: bool = True


@dataclass
class PolicyViolation:
    """Policy violation record"""
    rule_id: str
    rule_name: str
    severity: RiskLevel
    description: str
    location: str
    evidence: str
    remediation: str
    detected_at: str


class EnterpriseGovernance:
    """
    Enterprise Governance System

    Manages compliance rules, policies, and security governance
    for the agent colony.
    """

    def __init__(self):
        self.rules: Dict[str, GovernanceRule] = {}
        self.violations: List[PolicyViolation] = []
        self._init_default_rules()

    def _init_default_rules(self):
        """Initialize default enterprise governance rules"""

        # OWASP Top 10 Rules
        owasp_rules = [
            GovernanceRule(
                id="OWASP-A01",
                name="Broken Access Control",
                description="Check for proper access control implementation",
                framework=ComplianceFramework.OWASP,
                severity=RiskLevel.CRITICAL,
                check_function="check_access_control",
                remediation="Implement proper RBAC, deny by default, validate permissions server-side"
            ),
            GovernanceRule(
                id="OWASP-A02",
                name="Cryptographic Failures",
                description="Check for weak cryptography and data exposure",
                framework=ComplianceFramework.OWASP,
                severity=RiskLevel.HIGH,
                check_function="check_cryptography",
                remediation="Use strong encryption (AES-256), proper key management, TLS 1.3"
            ),
            GovernanceRule(
                id="OWASP-A03",
                name="Injection",
                description="Check for SQL, NoSQL, OS, LDAP injection vulnerabilities",
                framework=ComplianceFramework.OWASP,
                severity=RiskLevel.CRITICAL,
                check_function="check_injection",
                remediation="Use parameterized queries, input validation, escape special characters"
            ),
            GovernanceRule(
                id="OWASP-A04",
                name="Insecure Design",
                description="Check for security design flaws",
                framework=ComplianceFramework.OWASP,
                severity=RiskLevel.HIGH,
                check_function="check_secure_design",
                remediation="Apply threat modeling, secure design patterns, security requirements"
            ),
            GovernanceRule(
                id="OWASP-A05",
                name="Security Misconfiguration",
                description="Check for security misconfigurations",
                framework=ComplianceFramework.OWASP,
                severity=RiskLevel.MEDIUM,
                check_function="check_configuration",
                remediation="Harden configurations, remove defaults, automate security settings"
            ),
            GovernanceRule(
                id="OWASP-A06",
                name="Vulnerable Components",
                description="Check for outdated or vulnerable dependencies",
                framework=ComplianceFramework.OWASP,
                severity=RiskLevel.HIGH,
                check_function="check_dependencies",
                remediation="Regular updates, dependency scanning, remove unused components"
            ),
            GovernanceRule(
                id="OWASP-A07",
                name="Authentication Failures",
                description="Check for authentication and session management issues",
                framework=ComplianceFramework.OWASP,
                severity=RiskLevel.CRITICAL,
                check_function="check_authentication",
                remediation="Implement MFA, secure password policies, proper session management"
            ),
            GovernanceRule(
                id="OWASP-A08",
                name="Software and Data Integrity Failures",
                description="Check for integrity verification issues",
                framework=ComplianceFramework.OWASP,
                severity=RiskLevel.HIGH,
                check_function="check_integrity",
                remediation="Digital signatures, integrity checks, secure CI/CD pipeline"
            ),
            GovernanceRule(
                id="OWASP-A09",
                name="Security Logging and Monitoring Failures",
                description="Check for inadequate logging and monitoring",
                framework=ComplianceFramework.OWASP,
                severity=RiskLevel.MEDIUM,
                check_function="check_logging",
                remediation="Implement comprehensive logging, monitoring, alerting"
            ),
            GovernanceRule(
                id="OWASP-A10",
                name="Server-Side Request Forgery",
                description="Check for SSRF vulnerabilities",
                framework=ComplianceFramework.OWASP,
                severity=RiskLevel.HIGH,
                check_function="check_ssrf",
                remediation="Validate and sanitize URLs, whitelist allowed destinations"
            )
        ]

        # ISO 27001 Rules
        iso_rules = [
            GovernanceRule(
                id="ISO-A5",
                name="Information Security Policies",
                description="Check for documented security policies",
                framework=ComplianceFramework.ISO_27001,
                severity=RiskLevel.MEDIUM,
                check_function="check_security_policies",
                remediation="Document and maintain security policies, regular reviews"
            ),
            GovernanceRule(
                id="ISO-A6",
                name="Organization of Information Security",
                description="Check for security roles and responsibilities",
                framework=ComplianceFramework.ISO_27001,
                severity=RiskLevel.MEDIUM,
                check_function="check_security_organization",
                remediation="Define clear security roles, segregation of duties"
            ),
            GovernanceRule(
                id="ISO-A8",
                name="Asset Management",
                description="Check for proper asset inventory and classification",
                framework=ComplianceFramework.ISO_27001,
                severity=RiskLevel.MEDIUM,
                check_function="check_asset_management",
                remediation="Maintain asset inventory, classify data, define ownership"
            ),
            GovernanceRule(
                id="ISO-A9",
                name="Access Control",
                description="Check for access control policies and procedures",
                framework=ComplianceFramework.ISO_27001,
                severity=RiskLevel.HIGH,
                check_function="check_iso_access_control",
                remediation="Implement need-to-know, least privilege, regular access reviews"
            ),
            GovernanceRule(
                id="ISO-A12",
                name="Operations Security",
                description="Check for operational security procedures",
                framework=ComplianceFramework.ISO_27001,
                severity=RiskLevel.MEDIUM,
                check_function="check_operations_security",
                remediation="Document procedures, change management, capacity planning"
            ),
            GovernanceRule(
                id="ISO-A14",
                name="System Acquisition and Development",
                description="Check for secure development practices",
                framework=ComplianceFramework.ISO_27001,
                severity=RiskLevel.HIGH,
                check_function="check_secure_development",
                remediation="Security in SDLC, code review, security testing"
            ),
            GovernanceRule(
                id="ISO-A16",
                name="Incident Management",
                description="Check for incident response procedures",
                framework=ComplianceFramework.ISO_27001,
                severity=RiskLevel.HIGH,
                check_function="check_incident_management",
                remediation="Incident response plan, reporting procedures, lessons learned"
            ),
            GovernanceRule(
                id="ISO-A17",
                name="Business Continuity",
                description="Check for business continuity planning",
                framework=ComplianceFramework.ISO_27001,
                severity=RiskLevel.HIGH,
                check_function="check_business_continuity",
                remediation="BCP/DRP, regular testing, redundancy"
            )
        ]

        # DevSecOps Rules
        devsecops_rules = [
            GovernanceRule(
                id="DSO-001",
                name="Secrets in Code",
                description="Check for hardcoded secrets, keys, passwords",
                framework=ComplianceFramework.SOC2,
                severity=RiskLevel.CRITICAL,
                check_function="check_secrets",
                remediation="Use secret management tools, environment variables, vault"
            ),
            GovernanceRule(
                id="DSO-002",
                name="Secure CI/CD Pipeline",
                description="Check for secure CI/CD practices",
                framework=ComplianceFramework.SOC2,
                severity=RiskLevel.HIGH,
                check_function="check_cicd_security",
                remediation="Sign commits, secure runners, artifact verification"
            ),
            GovernanceRule(
                id="DSO-003",
                name="Container Security",
                description="Check for container security best practices",
                framework=ComplianceFramework.SOC2,
                severity=RiskLevel.HIGH,
                check_function="check_container_security",
                remediation="Minimal base images, non-root users, image scanning"
            ),
            GovernanceRule(
                id="DSO-004",
                name="Infrastructure as Code Security",
                description="Check for IaC security issues",
                framework=ComplianceFramework.SOC2,
                severity=RiskLevel.MEDIUM,
                check_function="check_iac_security",
                remediation="IaC scanning, policy as code, drift detection"
            )
        ]

        # Add all rules
        for rule in owasp_rules + iso_rules + devsecops_rules:
            self.rules[rule.id] = rule

    def add_rule(self, rule: GovernanceRule):
        """Add a custom governance rule"""
        self.rules[rule.id] = rule

    def remove_rule(self, rule_id: str) -> bool:
        """Remove a governance rule"""
        if rule_id in self.rules:
            del self.rules[rule_id]
            return True
        return False

    def enable_rule(self, rule_id: str) -> bool:
        """Enable a governance rule"""
        if rule_id in self.rules:
            self.rules[rule_id].enabled = True
            return True
        return False

    def disable_rule(self, rule_id: str) -> bool:
        """Disable a governance rule"""
        if rule_id in self.rules:
            self.rules[rule_id].enabled = False
            return True
        return False

    def get_rules_by_framework(self, framework: ComplianceFramework) -> List[GovernanceRule]:
        """Get all rules for a specific compliance framework"""
        return [r for r in self.rules.values() if r.framework == framework and r.enabled]

    def get_rules_by_severity(self, severity: RiskLevel) -> List[GovernanceRule]:
        """Get all rules of a specific severity"""
        return [r for r in self.rules.values() if r.severity == severity and r.enabled]

    def record_violation(
        self,
        rule_id: str,
        location: str,
        evidence: str,
        description: Optional[str] = None
    ) -> PolicyViolation:
        """Record a policy violation"""
        rule = self.rules.get(rule_id)
        if not rule:
            raise ValueError(f"Unknown rule: {rule_id}")

        violation = PolicyViolation(
            rule_id=rule_id,
            rule_name=rule.name,
            severity=rule.severity,
            description=description or rule.description,
            location=location,
            evidence=evidence,
            remediation=rule.remediation,
            detected_at=datetime.utcnow().isoformat()
        )

        self.violations.append(violation)
        return violation

    def get_violations(
        self,
        severity: Optional[RiskLevel] = None,
        framework: Optional[ComplianceFramework] = None
    ) -> List[PolicyViolation]:
        """Get recorded violations with optional filters"""
        results = self.violations

        if severity:
            results = [v for v in results if v.severity == severity]

        if framework:
            framework_rule_ids = {r.id for r in self.rules.values() if r.framework == framework}
            results = [v for v in results if v.rule_id in framework_rule_ids]

        return results

    def clear_violations(self):
        """Clear all recorded violations"""
        self.violations.clear()

    def generate_compliance_report(self, framework: Optional[ComplianceFramework] = None) -> Dict[str, Any]:
        """Generate a compliance report"""
        if framework:
            rules = self.get_rules_by_framework(framework)
            violations = self.get_violations(framework=framework)
        else:
            rules = [r for r in self.rules.values() if r.enabled]
            violations = self.violations

        # Count violations by severity
        severity_counts = {level: 0 for level in RiskLevel}
        for v in violations:
            severity_counts[v.severity] += 1

        # Calculate compliance score
        total_rules = len(rules)
        violated_rules = len(set(v.rule_id for v in violations))
        compliance_score = ((total_rules - violated_rules) / total_rules * 100) if total_rules > 0 else 100

        return {
            "framework": framework.value if framework else "all",
            "generated_at": datetime.utcnow().isoformat(),
            "total_rules": total_rules,
            "violated_rules": violated_rules,
            "compliance_score": round(compliance_score, 2),
            "severity_breakdown": {k.value: v for k, v in severity_counts.items()},
            "violations": [
                {
                    "rule_id": v.rule_id,
                    "rule_name": v.rule_name,
                    "severity": v.severity.value,
                    "location": v.location,
                    "evidence": v.evidence,
                    "remediation": v.remediation
                }
                for v in violations
            ],
            "recommendations": self._generate_recommendations(violations)
        }

    def _generate_recommendations(self, violations: List[PolicyViolation]) -> List[str]:
        """Generate prioritized recommendations based on violations"""
        recommendations = []

        # Group by severity
        critical = [v for v in violations if v.severity == RiskLevel.CRITICAL]
        high = [v for v in violations if v.severity == RiskLevel.HIGH]

        if critical:
            recommendations.append(
                f"IMMEDIATE ACTION: Address {len(critical)} critical violations first"
            )
            for v in critical[:3]:  # Top 3 critical
                recommendations.append(f"  - {v.rule_name}: {v.remediation}")

        if high:
            recommendations.append(
                f"HIGH PRIORITY: Address {len(high)} high-severity violations"
            )
            for v in high[:3]:  # Top 3 high
                recommendations.append(f"  - {v.rule_name}: {v.remediation}")

        if not violations:
            recommendations.append("No violations detected. Continue monitoring and regular audits.")

        return recommendations

    def get_risk_assessment(self) -> Dict[str, Any]:
        """Get overall risk assessment"""
        violations = self.violations

        if not violations:
            risk_level = "LOW"
            risk_score = 0
        else:
            # Calculate weighted risk score
            weights = {
                RiskLevel.CRITICAL: 10,
                RiskLevel.HIGH: 5,
                RiskLevel.MEDIUM: 2,
                RiskLevel.LOW: 1
            }

            risk_score = sum(weights[v.severity] for v in violations)

            if risk_score >= 50:
                risk_level = "CRITICAL"
            elif risk_score >= 25:
                risk_level = "HIGH"
            elif risk_score >= 10:
                risk_level = "MEDIUM"
            else:
                risk_level = "LOW"

        return {
            "risk_level": risk_level,
            "risk_score": risk_score,
            "total_violations": len(violations),
            "critical_count": len([v for v in violations if v.severity == RiskLevel.CRITICAL]),
            "high_count": len([v for v in violations if v.severity == RiskLevel.HIGH]),
            "assessment_date": datetime.utcnow().isoformat()
        }
