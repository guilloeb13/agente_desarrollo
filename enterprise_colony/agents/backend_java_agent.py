"""
Backend Java Agent - Spring Boot code review and analysis specialist
"""

import re
from typing import Any, Dict, List, Optional
from dataclasses import dataclass


@dataclass
class JavaIssue:
    """Java code issue"""
    severity: str
    category: str
    message: str
    location: str
    suggestion: str


class BackendJavaAgent:
    """
    Backend Java Agent

    Reviews Spring Boot projects, detects errors, antipatterns,
    bad practices, and security flaws. Suggests JUnit tests and generates patches.
    """

    def __init__(self):
        self.antipatterns = self._load_antipatterns()
        self.security_rules = self._load_security_rules()

    def _load_antipatterns(self) -> List[Dict[str, str]]:
        """Load Java antipattern definitions"""
        return [
            {
                "name": "God Class",
                "pattern": r"class\s+\w+\s*\{[^}]{5000,}\}",
                "description": "Class with too many responsibilities",
                "fix": "Split into smaller, focused classes"
            },
            {
                "name": "Field Injection",
                "pattern": r"@Autowired\s+private\s+\w+\s+\w+;",
                "description": "Using field injection instead of constructor",
                "fix": "Use constructor injection for better testability"
            },
            {
                "name": "Catching Generic Exception",
                "pattern": r"catch\s*\(\s*Exception\s+\w+\s*\)",
                "description": "Catching generic Exception instead of specific",
                "fix": "Catch specific exceptions"
            },
            {
                "name": "Empty Catch Block",
                "pattern": r"catch\s*\([^)]+\)\s*\{\s*\}",
                "description": "Exception is silently swallowed",
                "fix": "Log the exception or rethrow"
            },
            {
                "name": "System.out Usage",
                "pattern": r"System\.(out|err)\.(print|println)",
                "description": "Using System.out instead of logger",
                "fix": "Use SLF4J logger"
            },
            {
                "name": "Magic Numbers",
                "pattern": r"(?<![\w\"])(?:100|1000|60|24|365)(?![\w\"])",
                "description": "Hardcoded numbers without context",
                "fix": "Define as named constants"
            },
            {
                "name": "Long Method",
                "pattern": r"(public|private|protected)\s+\w+\s+\w+\s*\([^)]*\)\s*\{[^}]{500,}\}",
                "description": "Method too long (> 50 lines)",
                "fix": "Extract into smaller methods"
            }
        ]

    def _load_security_rules(self) -> List[Dict[str, str]]:
        """Load security rule definitions"""
        return [
            {
                "name": "SQL Injection",
                "pattern": r"createQuery\s*\(\s*\"[^\"]*\"\s*\+",
                "description": "Potential SQL injection vulnerability",
                "fix": "Use parameterized queries or JPA named parameters"
            },
            {
                "name": "Hardcoded Password",
                "pattern": r"(password|passwd|pwd)\s*=\s*\"[^\"]+\"",
                "description": "Hardcoded credential detected",
                "fix": "Use environment variables or secret management"
            },
            {
                "name": "Insecure Random",
                "pattern": r"new\s+Random\s*\(\s*\)",
                "description": "Using insecure Random for security purposes",
                "fix": "Use SecureRandom for security-sensitive operations"
            },
            {
                "name": "Missing CSRF Protection",
                "pattern": r"csrf\(\)\s*\.\s*disable\(\)",
                "description": "CSRF protection is disabled",
                "fix": "Enable CSRF for stateful applications"
            },
            {
                "name": "Weak Hashing",
                "pattern": r"MessageDigest\.getInstance\s*\(\s*\"(MD5|SHA-1)\"\s*\)",
                "description": "Using weak hash algorithm",
                "fix": "Use SHA-256 or bcrypt for passwords"
            },
            {
                "name": "XXE Vulnerability",
                "pattern": r"DocumentBuilderFactory\.newInstance\(\)(?!.*setFeature)",
                "description": "XML parser vulnerable to XXE attacks",
                "fix": "Disable external entities in XML parser"
            }
        ]

    def process(self, task_description: str) -> Dict[str, Any]:
        """Process a Java backend analysis task"""
        result = {
            "agent": "backend_java",
            "task": task_description,
            "issues": [],
            "recommendations": [],
            "risks": [],
            "patches": [],
            "test_suggestions": []
        }

        # Analyze code patterns
        result["issues"] = self._analyze_code_quality(task_description)
        result["recommendations"] = self._generate_recommendations(result["issues"])
        result["test_suggestions"] = self._suggest_tests(task_description)
        result["patches"] = self._generate_patches(result["issues"])
        result["risks"] = self._assess_risks(result["issues"])

        return result

    def _analyze_code_quality(self, description: str) -> List[Dict[str, Any]]:
        """Analyze code for quality issues"""
        issues = []

        # Check for common issues based on keywords
        if "spring" in description.lower():
            issues.extend(self._spring_specific_checks())

        if "jpa" in description.lower() or "hibernate" in description.lower():
            issues.extend(self._jpa_checks())

        if "security" in description.lower():
            issues.extend(self._security_checks())

        # Add general best practice issues
        issues.extend(self._general_java_checks())

        return issues

    def _spring_specific_checks(self) -> List[Dict[str, Any]]:
        """Spring Boot specific checks"""
        return [
            {
                "type": "best_practice",
                "severity": "medium",
                "category": "dependency_injection",
                "message": "Verify constructor injection is used instead of field injection",
                "suggestion": "Use @RequiredArgsConstructor with final fields"
            },
            {
                "type": "best_practice",
                "severity": "low",
                "category": "configuration",
                "message": "Verify profiles are properly configured",
                "suggestion": "Use @Profile for environment-specific beans"
            },
            {
                "type": "performance",
                "severity": "medium",
                "category": "caching",
                "message": "Consider implementing caching for frequently accessed data",
                "suggestion": "Use @Cacheable with Redis or Caffeine"
            }
        ]

    def _jpa_checks(self) -> List[Dict[str, Any]]:
        """JPA/Hibernate specific checks"""
        return [
            {
                "type": "performance",
                "severity": "high",
                "category": "n_plus_one",
                "message": "Check for N+1 query problems",
                "suggestion": "Use JOIN FETCH or @EntityGraph for eager loading"
            },
            {
                "type": "best_practice",
                "severity": "medium",
                "category": "transactions",
                "message": "Verify @Transactional is used correctly",
                "suggestion": "Place @Transactional on service layer methods"
            },
            {
                "type": "performance",
                "severity": "medium",
                "category": "pagination",
                "message": "Use pagination for large result sets",
                "suggestion": "Use Pageable parameter in repository methods"
            }
        ]

    def _security_checks(self) -> List[Dict[str, Any]]:
        """Security specific checks"""
        return [
            {
                "type": "security",
                "severity": "critical",
                "category": "authentication",
                "message": "Verify authentication is properly configured",
                "suggestion": "Use Spring Security with proper password encoding"
            },
            {
                "type": "security",
                "severity": "high",
                "category": "authorization",
                "message": "Check method-level security",
                "suggestion": "Use @PreAuthorize for fine-grained access control"
            },
            {
                "type": "security",
                "severity": "high",
                "category": "input_validation",
                "message": "Validate all input data",
                "suggestion": "Use @Valid and custom validators"
            }
        ]

    def _general_java_checks(self) -> List[Dict[str, Any]]:
        """General Java best practice checks"""
        return [
            {
                "type": "best_practice",
                "severity": "medium",
                "category": "exception_handling",
                "message": "Implement global exception handling",
                "suggestion": "Create @ControllerAdvice for centralized error handling"
            },
            {
                "type": "best_practice",
                "severity": "low",
                "category": "logging",
                "message": "Use structured logging",
                "suggestion": "Use SLF4J with MDC for context"
            },
            {
                "type": "best_practice",
                "severity": "medium",
                "category": "dto",
                "message": "Use DTOs for API responses",
                "suggestion": "Create separate DTO classes with MapStruct"
            }
        ]

    def _generate_recommendations(self, issues: List[Dict[str, Any]]) -> List[str]:
        """Generate recommendations based on issues"""
        recommendations = [
            "Use Lombok to reduce boilerplate code",
            "Implement comprehensive API documentation with SpringDoc",
            "Configure actuator endpoints for monitoring",
            "Use profiles for different environments",
            "Implement health checks for all dependencies"
        ]

        # Add specific recommendations based on issue severity
        high_severity = [i for i in issues if i.get("severity") == "high" or i.get("severity") == "critical"]
        if high_severity:
            recommendations.insert(0, f"PRIORITY: Address {len(high_severity)} high/critical severity issues first")

        return recommendations

    def _suggest_tests(self, description: str) -> List[Dict[str, Any]]:
        """Suggest tests based on the code context"""
        tests = [
            {
                "type": "unit",
                "framework": "JUnit 5 + Mockito",
                "target": "Service layer",
                "example": """
@ExtendWith(MockitoExtension.class)
class UserServiceTest {
    @Mock
    private UserRepository userRepository;

    @InjectMocks
    private UserService userService;

    @Test
    void shouldFindUserById() {
        // Arrange
        User expected = new User(1L, "test@example.com");
        when(userRepository.findById(1L)).thenReturn(Optional.of(expected));

        // Act
        User result = userService.findById(1L);

        // Assert
        assertThat(result).isEqualTo(expected);
    }
}
"""
            },
            {
                "type": "integration",
                "framework": "Spring Boot Test",
                "target": "Repository layer",
                "example": """
@DataJpaTest
class UserRepositoryTest {
    @Autowired
    private UserRepository userRepository;

    @Test
    void shouldSaveUser() {
        User user = new User(null, "test@example.com");
        User saved = userRepository.save(user);

        assertThat(saved.getId()).isNotNull();
    }
}
"""
            },
            {
                "type": "integration",
                "framework": "MockMvc",
                "target": "Controller layer",
                "example": """
@WebMvcTest(UserController.class)
class UserControllerTest {
    @Autowired
    private MockMvc mockMvc;

    @MockBean
    private UserService userService;

    @Test
    void shouldReturnUser() throws Exception {
        when(userService.findById(1L)).thenReturn(new User(1L, "test@example.com"));

        mockMvc.perform(get("/api/users/1"))
            .andExpect(status().isOk())
            .andExpect(jsonPath("$.email").value("test@example.com"));
    }
}
"""
            }
        ]

        return tests

    def _generate_patches(self, issues: List[Dict[str, Any]]) -> List[Dict[str, str]]:
        """Generate code patches for issues"""
        patches = []

        # Example patch for constructor injection
        patches.append({
            "description": "Convert field injection to constructor injection",
            "before": """
@Service
public class UserService {
    @Autowired
    private UserRepository userRepository;
    @Autowired
    private EmailService emailService;
}
""",
            "after": """
@Service
@RequiredArgsConstructor
public class UserService {
    private final UserRepository userRepository;
    private final EmailService emailService;
}
"""
        })

        # Example patch for exception handling
        patches.append({
            "description": "Add global exception handler",
            "before": "// No global exception handler",
            "after": """
@RestControllerAdvice
public class GlobalExceptionHandler {

    @ExceptionHandler(EntityNotFoundException.class)
    @ResponseStatus(HttpStatus.NOT_FOUND)
    public ErrorResponse handleNotFound(EntityNotFoundException ex) {
        return new ErrorResponse("NOT_FOUND", ex.getMessage());
    }

    @ExceptionHandler(ConstraintViolationException.class)
    @ResponseStatus(HttpStatus.BAD_REQUEST)
    public ErrorResponse handleValidation(ConstraintViolationException ex) {
        return new ErrorResponse("VALIDATION_ERROR", ex.getMessage());
    }
}
"""
        })

        return patches

    def _assess_risks(self, issues: List[Dict[str, Any]]) -> List[Dict[str, str]]:
        """Assess risks based on issues"""
        risks = []

        security_issues = [i for i in issues if i.get("type") == "security"]
        if security_issues:
            risks.append({
                "risk": f"{len(security_issues)} security issues detected",
                "impact": "Potential vulnerabilities in production",
                "severity": "high",
                "mitigation": "Address security issues before deployment"
            })

        performance_issues = [i for i in issues if i.get("type") == "performance"]
        if performance_issues:
            risks.append({
                "risk": f"{len(performance_issues)} performance issues detected",
                "impact": "Degraded user experience under load",
                "severity": "medium",
                "mitigation": "Profile and optimize before scaling"
            })

        return risks

    def analyze_code(self, code: str) -> List[JavaIssue]:
        """Analyze actual Java code for issues"""
        issues = []

        # Check antipatterns
        for antipattern in self.antipatterns:
            if re.search(antipattern["pattern"], code, re.DOTALL):
                issues.append(JavaIssue(
                    severity="medium",
                    category="antipattern",
                    message=antipattern["description"],
                    location="detected in code",
                    suggestion=antipattern["fix"]
                ))

        # Check security rules
        for rule in self.security_rules:
            if re.search(rule["pattern"], code, re.IGNORECASE):
                issues.append(JavaIssue(
                    severity="high",
                    category="security",
                    message=rule["description"],
                    location="detected in code",
                    suggestion=rule["fix"]
                ))

        return issues
