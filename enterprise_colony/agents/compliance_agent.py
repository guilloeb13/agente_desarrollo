"""
Compliance Agent - Regulatory compliance and audit specialist
"""

from typing import Any, Dict, List
from datetime import datetime


class ComplianceAgent:
    """
    Compliance Agent

    Handles ISO 27001, OWASP ASVS, automated auditing,
    and evidence generation.
    """

    def __init__(self):
        self.frameworks = self._load_compliance_frameworks()

    def _load_compliance_frameworks(self) -> Dict[str, Dict[str, Any]]:
        """Load compliance framework definitions"""
        return {
            "iso_27001": {
                "name": "ISO/IEC 27001:2022",
                "description": "Information Security Management System",
                "controls": {
                    "A.5": "Organizational controls",
                    "A.6": "People controls",
                    "A.7": "Physical controls",
                    "A.8": "Technological controls"
                },
                "key_requirements": [
                    "Risk assessment",
                    "Security policies",
                    "Asset management",
                    "Access control",
                    "Cryptography",
                    "Operations security",
                    "Incident management",
                    "Business continuity"
                ]
            },
            "owasp_asvs": {
                "name": "OWASP ASVS 4.0",
                "description": "Application Security Verification Standard",
                "levels": {
                    "1": "Opportunistic - Basic security",
                    "2": "Standard - Most applications",
                    "3": "Advanced - Critical applications"
                },
                "categories": {
                    "V1": "Architecture, Design and Threat Modeling",
                    "V2": "Authentication",
                    "V3": "Session Management",
                    "V4": "Access Control",
                    "V5": "Validation, Sanitization and Encoding",
                    "V6": "Cryptography",
                    "V7": "Error Handling and Logging",
                    "V8": "Data Protection",
                    "V9": "Communication",
                    "V10": "Malicious Code",
                    "V11": "Business Logic",
                    "V12": "Files and Resources",
                    "V13": "API and Web Service",
                    "V14": "Configuration"
                }
            },
            "gdpr": {
                "name": "GDPR",
                "description": "General Data Protection Regulation",
                "principles": [
                    "Lawfulness, fairness, transparency",
                    "Purpose limitation",
                    "Data minimization",
                    "Accuracy",
                    "Storage limitation",
                    "Integrity and confidentiality",
                    "Accountability"
                ],
                "rights": [
                    "Right to access",
                    "Right to rectification",
                    "Right to erasure",
                    "Right to data portability",
                    "Right to object"
                ]
            },
            "soc2": {
                "name": "SOC 2",
                "description": "Service Organization Control 2",
                "trust_principles": {
                    "security": "Protection against unauthorized access",
                    "availability": "System available for operation",
                    "processing_integrity": "Complete, valid, accurate processing",
                    "confidentiality": "Confidential information protected",
                    "privacy": "Personal information collected, used, retained properly"
                }
            }
        }

    def process(self, task_description: str) -> Dict[str, Any]:
        """Process a compliance task"""
        result = {
            "agent": "compliance",
            "task": task_description,
            "compliance_status": {},
            "audit_findings": [],
            "recommendations": [],
            "evidence_requirements": [],
            "risks": []
        }

        result["compliance_status"] = self._check_compliance(task_description)
        result["audit_findings"] = self._conduct_audit()
        result["recommendations"] = self._generate_recommendations()
        result["evidence_requirements"] = self._define_evidence_requirements()
        result["risks"] = self._assess_compliance_risks()

        return result

    def _check_compliance(self, description: str) -> Dict[str, Any]:
        """Check compliance status"""
        status = {}
        desc_lower = description.lower()

        for framework_id, framework in self.frameworks.items():
            if framework_id in desc_lower or framework["name"].lower() in desc_lower or "all" in desc_lower:
                status[framework_id] = {
                    "framework": framework["name"],
                    "status": "requires_review",
                    "applicable": True
                }

        if not status:
            # Default to common frameworks
            status["iso_27001"] = {
                "framework": self.frameworks["iso_27001"]["name"],
                "status": "requires_review",
                "applicable": True
            }
            status["owasp_asvs"] = {
                "framework": self.frameworks["owasp_asvs"]["name"],
                "status": "requires_review",
                "applicable": True
            }

        return status

    def _conduct_audit(self) -> List[Dict[str, Any]]:
        """Conduct compliance audit"""
        findings = []

        # ISO 27001 findings
        findings.extend([
            {
                "framework": "ISO 27001",
                "control": "A.5.1 - Information security policies",
                "finding": "Verify security policies are documented and approved",
                "severity": "medium",
                "status": "open",
                "evidence_needed": ["Policy documents", "Approval records"]
            },
            {
                "framework": "ISO 27001",
                "control": "A.8.1 - User endpoint devices",
                "finding": "Verify endpoint security controls",
                "severity": "medium",
                "status": "open",
                "evidence_needed": ["Device inventory", "Security configurations"]
            },
            {
                "framework": "ISO 27001",
                "control": "A.8.16 - Monitoring activities",
                "finding": "Verify logging and monitoring is implemented",
                "severity": "high",
                "status": "open",
                "evidence_needed": ["Log retention policy", "Monitoring dashboards"]
            }
        ])

        # OWASP ASVS findings
        findings.extend([
            {
                "framework": "OWASP ASVS",
                "control": "V2.1 - Password Security",
                "finding": "Verify password requirements meet ASVS Level 2",
                "severity": "high",
                "status": "open",
                "evidence_needed": ["Password policy", "Implementation evidence"]
            },
            {
                "framework": "OWASP ASVS",
                "control": "V3.2 - Session Binding",
                "finding": "Verify sessions are bound to user context",
                "severity": "high",
                "status": "open",
                "evidence_needed": ["Session implementation", "Test results"]
            },
            {
                "framework": "OWASP ASVS",
                "control": "V7.1 - Log Content",
                "finding": "Verify security events are logged",
                "severity": "medium",
                "status": "open",
                "evidence_needed": ["Logging implementation", "Sample logs"]
            }
        ])

        # GDPR findings (if applicable)
        findings.extend([
            {
                "framework": "GDPR",
                "control": "Article 30 - Records of processing",
                "finding": "Verify processing activities are documented",
                "severity": "high",
                "status": "open",
                "evidence_needed": ["Processing records", "Data flow diagrams"]
            },
            {
                "framework": "GDPR",
                "control": "Article 32 - Security of processing",
                "finding": "Verify appropriate technical measures",
                "severity": "high",
                "status": "open",
                "evidence_needed": ["Security controls", "Risk assessment"]
            }
        ])

        return findings

    def _generate_recommendations(self) -> List[str]:
        """Generate compliance recommendations"""
        return [
            "Maintain comprehensive documentation for all security controls",
            "Implement automated compliance monitoring",
            "Conduct regular internal audits (quarterly minimum)",
            "Establish evidence collection procedures",
            "Create compliance dashboard for real-time status",
            "Train staff on compliance requirements",
            "Implement data classification scheme",
            "Document all data processing activities",
            "Establish incident response procedures",
            "Create business continuity and disaster recovery plans",
            "Implement access review procedures",
            "Maintain vendor risk assessment program"
        ]

    def _define_evidence_requirements(self) -> List[Dict[str, Any]]:
        """Define evidence requirements for compliance"""
        return [
            {
                "evidence_type": "Policy Documents",
                "description": "Documented security policies and procedures",
                "required_for": ["ISO 27001", "SOC 2"],
                "retention": "3 years",
                "examples": [
                    "Information Security Policy",
                    "Acceptable Use Policy",
                    "Incident Response Policy",
                    "Change Management Policy"
                ]
            },
            {
                "evidence_type": "Risk Assessments",
                "description": "Risk identification and treatment documentation",
                "required_for": ["ISO 27001", "GDPR"],
                "retention": "3 years",
                "examples": [
                    "Annual risk assessment",
                    "DPIA for data processing",
                    "Third-party risk assessments"
                ]
            },
            {
                "evidence_type": "Access Control Records",
                "description": "User access and permission documentation",
                "required_for": ["ISO 27001", "SOC 2", "GDPR"],
                "retention": "2 years",
                "examples": [
                    "User access reviews",
                    "Privileged access logs",
                    "Termination records"
                ]
            },
            {
                "evidence_type": "Security Logs",
                "description": "System and application security logs",
                "required_for": ["ISO 27001", "OWASP ASVS", "SOC 2"],
                "retention": "90 days minimum",
                "examples": [
                    "Authentication logs",
                    "Authorization failures",
                    "Security event logs"
                ]
            },
            {
                "evidence_type": "Training Records",
                "description": "Security awareness training documentation",
                "required_for": ["ISO 27001", "SOC 2"],
                "retention": "3 years",
                "examples": [
                    "Training completion records",
                    "Acknowledgment forms",
                    "Quiz results"
                ]
            },
            {
                "evidence_type": "Incident Records",
                "description": "Security incident documentation",
                "required_for": ["ISO 27001", "GDPR", "SOC 2"],
                "retention": "3 years",
                "examples": [
                    "Incident reports",
                    "Response timelines",
                    "Lessons learned"
                ]
            }
        ]

    def _assess_compliance_risks(self) -> List[Dict[str, str]]:
        """Assess compliance-related risks"""
        return [
            {
                "risk": "Regulatory non-compliance",
                "impact": "Legal penalties, reputational damage",
                "severity": "critical",
                "mitigation": "Implement compliance program, regular audits"
            },
            {
                "risk": "Insufficient documentation",
                "impact": "Audit failures, unable to prove compliance",
                "severity": "high",
                "mitigation": "Establish documentation procedures"
            },
            {
                "risk": "Data breach notification failure",
                "impact": "GDPR fines, regulatory action",
                "severity": "critical",
                "mitigation": "Implement breach detection and notification procedures"
            },
            {
                "risk": "Third-party compliance gaps",
                "impact": "Inherited compliance violations",
                "severity": "high",
                "mitigation": "Vendor risk assessment program"
            },
            {
                "risk": "Lack of compliance awareness",
                "impact": "Unintentional violations",
                "severity": "medium",
                "mitigation": "Regular training and awareness programs"
            }
        ]

    def full_audit(self) -> Dict[str, Any]:
        """Conduct full compliance audit across all frameworks"""
        audit_report = {
            "audit_id": f"AUDIT-{datetime.utcnow().strftime('%Y%m%d-%H%M%S')}",
            "audit_date": datetime.utcnow().isoformat(),
            "frameworks_assessed": [],
            "overall_compliance_score": 0,
            "findings_summary": {
                "critical": 0,
                "high": 0,
                "medium": 0,
                "low": 0
            },
            "frameworks": {}
        }

        for framework_id, framework in self.frameworks.items():
            framework_audit = {
                "name": framework["name"],
                "description": framework["description"],
                "controls_checked": 0,
                "compliant_controls": 0,
                "findings": []
            }

            # Simulate control checks
            if framework_id == "iso_27001":
                framework_audit["controls_checked"] = 93  # ISO 27001:2022 has 93 controls
                framework_audit["compliant_controls"] = 65
            elif framework_id == "owasp_asvs":
                framework_audit["controls_checked"] = 286  # ASVS has 286 requirements
                framework_audit["compliant_controls"] = 200
            elif framework_id == "gdpr":
                framework_audit["controls_checked"] = 7  # 7 principles
                framework_audit["compliant_controls"] = 5
            elif framework_id == "soc2":
                framework_audit["controls_checked"] = 64
                framework_audit["compliant_controls"] = 50

            framework_audit["compliance_percentage"] = round(
                (framework_audit["compliant_controls"] / framework_audit["controls_checked"] * 100), 2
            )

            audit_report["frameworks"][framework_id] = framework_audit
            audit_report["frameworks_assessed"].append(framework["name"])

        # Calculate overall score
        total_controls = sum(f["controls_checked"] for f in audit_report["frameworks"].values())
        total_compliant = sum(f["compliant_controls"] for f in audit_report["frameworks"].values())
        audit_report["overall_compliance_score"] = round((total_compliant / total_controls * 100), 2)

        return audit_report

    def generate_compliance_report(self, framework: str) -> Dict[str, Any]:
        """Generate detailed compliance report for specific framework"""
        if framework not in self.frameworks:
            return {"error": f"Unknown framework: {framework}"}

        fw = self.frameworks[framework]

        report = {
            "framework": fw["name"],
            "description": fw["description"],
            "report_date": datetime.utcnow().isoformat(),
            "status": "in_progress",
            "compliance_percentage": 70,  # Example
            "gaps": [],
            "recommendations": [],
            "next_steps": []
        }

        if framework == "iso_27001":
            report["gaps"] = [
                "A.5.1 - Security policies need management approval",
                "A.8.16 - Monitoring activities need enhancement",
                "A.16.1 - Incident management procedures incomplete"
            ]
            report["recommendations"] = [
                "Formalize security policy approval process",
                "Implement SIEM for comprehensive monitoring",
                "Document and test incident response procedures"
            ]

        elif framework == "owasp_asvs":
            report["gaps"] = [
                "V2.1 - Password policy doesn't meet Level 2 requirements",
                "V7.1 - Security logging incomplete",
                "V13.2 - RESTful API security headers missing"
            ]
            report["recommendations"] = [
                "Update password policy: 12+ chars, complexity requirements",
                "Implement comprehensive security event logging",
                "Add security headers to all API responses"
            ]

        return report
