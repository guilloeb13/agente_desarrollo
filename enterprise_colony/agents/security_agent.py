"""
Security Agent - DevSecOps and vulnerability analysis specialist
"""

from typing import Any, Dict, List
from datetime import datetime


class SecurityAgent:
    """
    Security Agent

    Performs CVE analysis, OWASP Top 10 checks, dependency scanning,
    MITRE ATT&CK mapping, and suggests code hardening.
    """

    def __init__(self):
        self.owasp_top_10 = self._load_owasp_top_10()
        self.mitre_techniques = self._load_mitre_techniques()

    def _load_owasp_top_10(self) -> List[Dict[str, Any]]:
        """Load OWASP Top 10 2021"""
        return [
            {
                "id": "A01:2021",
                "name": "Broken Access Control",
                "description": "Restrictions on authenticated users not properly enforced",
                "prevention": [
                    "Deny by default",
                    "Implement access control mechanisms once and reuse",
                    "Model access controls should enforce record ownership",
                    "Disable directory listing",
                    "Log access control failures"
                ]
            },
            {
                "id": "A02:2021",
                "name": "Cryptographic Failures",
                "description": "Failures related to cryptography leading to sensitive data exposure",
                "prevention": [
                    "Classify data and identify sensitive data",
                    "Don't store sensitive data unnecessarily",
                    "Encrypt all sensitive data at rest",
                    "Use strong algorithms and key management",
                    "Encrypt data in transit with TLS"
                ]
            },
            {
                "id": "A03:2021",
                "name": "Injection",
                "description": "User-supplied data not validated, filtered, or sanitized",
                "prevention": [
                    "Use safe API that avoids interpreter",
                    "Use parameterized queries",
                    "Use positive server-side input validation",
                    "Escape special characters",
                    "Use LIMIT to prevent mass disclosure"
                ]
            },
            {
                "id": "A04:2021",
                "name": "Insecure Design",
                "description": "Missing or ineffective security controls in design",
                "prevention": [
                    "Establish secure development lifecycle",
                    "Use threat modeling",
                    "Integrate security in all stages",
                    "Use secure design patterns",
                    "Write unit and integration tests for critical flows"
                ]
            },
            {
                "id": "A05:2021",
                "name": "Security Misconfiguration",
                "description": "Missing or incorrect security hardening",
                "prevention": [
                    "Repeatable hardening process",
                    "Minimal platform",
                    "Review and update configurations",
                    "Segmented architecture",
                    "Send security directives to clients"
                ]
            },
            {
                "id": "A06:2021",
                "name": "Vulnerable and Outdated Components",
                "description": "Using components with known vulnerabilities",
                "prevention": [
                    "Remove unused dependencies",
                    "Inventory component versions",
                    "Monitor for CVEs",
                    "Obtain components from official sources",
                    "Monitor for unmaintained libraries"
                ]
            },
            {
                "id": "A07:2021",
                "name": "Identification and Authentication Failures",
                "description": "Weaknesses in authentication and session management",
                "prevention": [
                    "Implement multi-factor authentication",
                    "Don't ship with default credentials",
                    "Implement weak password checks",
                    "Limit failed login attempts",
                    "Use secure session management"
                ]
            },
            {
                "id": "A08:2021",
                "name": "Software and Data Integrity Failures",
                "description": "Code and infrastructure without integrity verification",
                "prevention": [
                    "Use digital signatures",
                    "Verify libraries from trusted repositories",
                    "Use software composition analysis",
                    "Ensure CI/CD has proper integrity checks",
                    "Ensure serialized data is signed"
                ]
            },
            {
                "id": "A09:2021",
                "name": "Security Logging and Monitoring Failures",
                "description": "Insufficient logging, detection, monitoring",
                "prevention": [
                    "Log all login and access control failures",
                    "Ensure logs are in format for log management",
                    "Ensure high-value transactions have audit trail",
                    "Establish monitoring and alerting",
                    "Establish incident response plan"
                ]
            },
            {
                "id": "A10:2021",
                "name": "Server-Side Request Forgery (SSRF)",
                "description": "Fetching remote resource without validating URL",
                "prevention": [
                    "Sanitize and validate all input",
                    "Enforce URL schema and destination",
                    "Don't send raw responses to clients",
                    "Disable HTTP redirections",
                    "Use allowlist for network access"
                ]
            }
        ]

    def _load_mitre_techniques(self) -> Dict[str, Dict[str, str]]:
        """Load relevant MITRE ATT&CK techniques"""
        return {
            "T1190": {
                "name": "Exploit Public-Facing Application",
                "tactic": "Initial Access",
                "description": "Adversaries may exploit vulnerabilities in internet-facing systems",
                "mitigations": ["Application isolation", "Exploit protection", "Network segmentation"]
            },
            "T1059": {
                "name": "Command and Scripting Interpreter",
                "tactic": "Execution",
                "description": "Adversaries may abuse command and script interpreters",
                "mitigations": ["Disable unused interpreters", "Restrict command execution"]
            },
            "T1078": {
                "name": "Valid Accounts",
                "tactic": "Defense Evasion, Persistence",
                "description": "Adversaries may obtain and use credentials",
                "mitigations": ["MFA", "Password policies", "Privileged account management"]
            },
            "T1552": {
                "name": "Unsecured Credentials",
                "tactic": "Credential Access",
                "description": "Adversaries may search for unsecured credentials",
                "mitigations": ["Audit", "Encrypt sensitive data", "Password policies"]
            },
            "T1110": {
                "name": "Brute Force",
                "tactic": "Credential Access",
                "description": "Adversaries may use brute force to gain access",
                "mitigations": ["Account lockout", "MFA", "Password policies"]
            }
        }

    def process(self, task_description: str) -> Dict[str, Any]:
        """Process a security analysis task"""
        result = {
            "agent": "security",
            "task": task_description,
            "vulnerabilities": [],
            "owasp_analysis": [],
            "mitre_mapping": [],
            "recommendations": [],
            "risks": [],
            "patches": [],
            "compliance_issues": []
        }

        result["vulnerabilities"] = self._scan_vulnerabilities(task_description)
        result["owasp_analysis"] = self._analyze_owasp(task_description)
        result["mitre_mapping"] = self._map_to_mitre(result["vulnerabilities"])
        result["recommendations"] = self._generate_recommendations(result["vulnerabilities"])
        result["risks"] = self._assess_risks(result["vulnerabilities"])
        result["patches"] = self._generate_security_patches()
        result["compliance_issues"] = self._check_compliance()

        return result

    def _scan_vulnerabilities(self, description: str) -> List[Dict[str, Any]]:
        """Scan for potential vulnerabilities"""
        vulnerabilities = []

        # Check for common vulnerability patterns
        vuln_checks = [
            {
                "keywords": ["sql", "query", "database"],
                "vuln": {
                    "type": "SQL Injection",
                    "severity": "critical",
                    "cwe": "CWE-89",
                    "description": "Potential SQL injection vulnerability",
                    "recommendation": "Use parameterized queries or ORM"
                }
            },
            {
                "keywords": ["auth", "login", "password"],
                "vuln": {
                    "type": "Authentication Weakness",
                    "severity": "high",
                    "cwe": "CWE-287",
                    "description": "Verify authentication implementation",
                    "recommendation": "Implement MFA, use bcrypt, add rate limiting"
                }
            },
            {
                "keywords": ["api", "rest", "endpoint"],
                "vuln": {
                    "type": "API Security",
                    "severity": "high",
                    "cwe": "CWE-284",
                    "description": "API endpoint security verification needed",
                    "recommendation": "Implement proper authentication and authorization"
                }
            },
            {
                "keywords": ["file", "upload", "download"],
                "vuln": {
                    "type": "File Upload Vulnerability",
                    "severity": "high",
                    "cwe": "CWE-434",
                    "description": "File upload functionality needs validation",
                    "recommendation": "Validate file types, scan for malware, limit size"
                }
            },
            {
                "keywords": ["session", "cookie", "token"],
                "vuln": {
                    "type": "Session Management",
                    "severity": "high",
                    "cwe": "CWE-384",
                    "description": "Session management security check needed",
                    "recommendation": "Use secure cookies, implement rotation, set expiry"
                }
            }
        ]

        desc_lower = description.lower()
        for check in vuln_checks:
            if any(kw in desc_lower for kw in check["keywords"]):
                vulnerabilities.append(check["vuln"])

        return vulnerabilities

    def _analyze_owasp(self, description: str) -> List[Dict[str, Any]]:
        """Analyze against OWASP Top 10"""
        relevant = []

        # Map keywords to OWASP categories
        keyword_mapping = {
            "A01:2021": ["access", "permission", "role", "authorize"],
            "A02:2021": ["encrypt", "password", "secret", "key", "hash"],
            "A03:2021": ["sql", "query", "input", "command", "shell"],
            "A04:2021": ["design", "architecture", "flow"],
            "A05:2021": ["config", "header", "cors", "csrf"],
            "A06:2021": ["dependency", "library", "package", "npm", "maven"],
            "A07:2021": ["auth", "login", "session", "password"],
            "A08:2021": ["ci/cd", "pipeline", "deploy", "integrity"],
            "A09:2021": ["log", "monitor", "alert", "audit"],
            "A10:2021": ["url", "fetch", "request", "redirect"]
        }

        desc_lower = description.lower()
        for owasp in self.owasp_top_10:
            keywords = keyword_mapping.get(owasp["id"], [])
            if any(kw in desc_lower for kw in keywords):
                relevant.append({
                    "id": owasp["id"],
                    "name": owasp["name"],
                    "applicable": True,
                    "prevention_measures": owasp["prevention"]
                })

        return relevant

    def _map_to_mitre(self, vulnerabilities: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """Map vulnerabilities to MITRE ATT&CK"""
        mappings = []

        vuln_to_mitre = {
            "SQL Injection": ["T1190"],
            "Authentication Weakness": ["T1078", "T1110"],
            "API Security": ["T1190"],
            "Session Management": ["T1078"]
        }

        for vuln in vulnerabilities:
            technique_ids = vuln_to_mitre.get(vuln["type"], [])
            for tid in technique_ids:
                if tid in self.mitre_techniques:
                    tech = self.mitre_techniques[tid]
                    mappings.append({
                        "vulnerability": vuln["type"],
                        "technique_id": tid,
                        "technique_name": tech["name"],
                        "tactic": tech["tactic"],
                        "mitigations": tech["mitigations"]
                    })

        return mappings

    def _generate_recommendations(self, vulnerabilities: List[Dict[str, Any]]) -> List[str]:
        """Generate security recommendations"""
        recommendations = [
            "Implement Security Headers (CSP, HSTS, X-Frame-Options)",
            "Enable HTTPS everywhere with TLS 1.3",
            "Implement rate limiting for all endpoints",
            "Use Content Security Policy to prevent XSS",
            "Enable HTTP Strict Transport Security",
            "Implement proper CORS configuration",
            "Use secure cookie attributes (HttpOnly, Secure, SameSite)",
            "Implement input validation and output encoding",
            "Use security linters (ESLint security plugins, SpotBugs)",
            "Perform regular dependency vulnerability scanning"
        ]

        # Add vulnerability-specific recommendations
        for vuln in vulnerabilities:
            if vuln.get("recommendation"):
                recommendations.insert(0, f"[{vuln['severity'].upper()}] {vuln['recommendation']}")

        return recommendations

    def _assess_risks(self, vulnerabilities: List[Dict[str, Any]]) -> List[Dict[str, str]]:
        """Assess security risks"""
        risks = []

        critical = [v for v in vulnerabilities if v.get("severity") == "critical"]
        high = [v for v in vulnerabilities if v.get("severity") == "high"]

        if critical:
            risks.append({
                "risk": f"{len(critical)} critical vulnerabilities detected",
                "impact": "System compromise, data breach",
                "severity": "critical",
                "mitigation": "Immediate remediation required"
            })

        if high:
            risks.append({
                "risk": f"{len(high)} high severity vulnerabilities",
                "impact": "Significant security exposure",
                "severity": "high",
                "mitigation": "Prioritize fixes in current sprint"
            })

        # Standard security risks
        risks.extend([
            {
                "risk": "Outdated dependencies",
                "impact": "Known vulnerabilities exploitable",
                "severity": "high",
                "mitigation": "Regular dependency updates and scanning"
            },
            {
                "risk": "Insufficient logging",
                "impact": "Unable to detect or investigate breaches",
                "severity": "medium",
                "mitigation": "Implement comprehensive security logging"
            }
        ])

        return risks

    def _generate_security_patches(self) -> List[Dict[str, str]]:
        """Generate security-related patches"""
        return [
            {
                "description": "Add security headers middleware",
                "code": """
// Express security headers
const helmet = require('helmet');

app.use(helmet({
  contentSecurityPolicy: {
    directives: {
      defaultSrc: ["'self'"],
      scriptSrc: ["'self'"],
      styleSrc: ["'self'", "'unsafe-inline'"],
      imgSrc: ["'self'", "data:", "https:"],
      connectSrc: ["'self'"],
      fontSrc: ["'self'"],
      objectSrc: ["'none'"],
      mediaSrc: ["'self'"],
      frameSrc: ["'none'"]
    }
  },
  hsts: {
    maxAge: 31536000,
    includeSubDomains: true,
    preload: true
  }
}));
"""
            },
            {
                "description": "Implement rate limiting",
                "code": """
// Rate limiting configuration
const rateLimit = require('express-rate-limit');

const limiter = rateLimit({
  windowMs: 15 * 60 * 1000, // 15 minutes
  max: 100, // Limit each IP to 100 requests per windowMs
  message: 'Too many requests from this IP',
  standardHeaders: true,
  legacyHeaders: false,
  handler: (req, res) => {
    logger.warn(`Rate limit exceeded for IP: ${req.ip}`);
    res.status(429).json({ error: 'Too many requests' });
  }
});

// Apply to all routes
app.use('/api/', limiter);

// Stricter limit for auth routes
const authLimiter = rateLimit({
  windowMs: 15 * 60 * 1000,
  max: 5,
  message: 'Too many login attempts'
});
app.use('/api/auth/login', authLimiter);
"""
            },
            {
                "description": "Secure password hashing",
                "code": """
// bcrypt password hashing
const bcrypt = require('bcrypt');

const SALT_ROUNDS = 12;

async function hashPassword(password) {
  return bcrypt.hash(password, SALT_ROUNDS);
}

async function verifyPassword(password, hash) {
  return bcrypt.compare(password, hash);
}

// Password strength validation
function validatePasswordStrength(password) {
  const minLength = 12;
  const hasUppercase = /[A-Z]/.test(password);
  const hasLowercase = /[a-z]/.test(password);
  const hasNumbers = /\\d/.test(password);
  const hasSpecial = /[!@#$%^&*(),.?":{}|<>]/.test(password);

  if (password.length < minLength) {
    throw new Error(`Password must be at least ${minLength} characters`);
  }
  if (!hasUppercase || !hasLowercase || !hasNumbers || !hasSpecial) {
    throw new Error('Password must contain uppercase, lowercase, numbers, and special characters');
  }
  return true;
}
"""
            }
        ]

    def _check_compliance(self) -> List[Dict[str, Any]]:
        """Check for compliance issues"""
        return [
            {
                "standard": "OWASP ASVS",
                "requirement": "V2.1 - Password Security",
                "status": "review_required",
                "action": "Verify password hashing uses bcrypt/argon2"
            },
            {
                "standard": "OWASP ASVS",
                "requirement": "V3.2 - Session Binding",
                "status": "review_required",
                "action": "Verify session is bound to user identity"
            },
            {
                "standard": "OWASP ASVS",
                "requirement": "V5.2 - Output Encoding",
                "status": "review_required",
                "action": "Verify proper output encoding to prevent XSS"
            }
        ]

    def scan_dependencies(self, dependencies: List[Dict[str, str]]) -> List[Dict[str, Any]]:
        """Scan dependencies for known vulnerabilities"""
        # In production, this would integrate with CVE databases
        return [
            {
                "package": dep["name"],
                "version": dep["version"],
                "vulnerabilities": [],
                "recommendation": "Keep updated to latest stable version"
            }
            for dep in dependencies
        ]
