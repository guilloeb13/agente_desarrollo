"""
Backend Node Agent - Node.js/Express code review and analysis specialist
"""

import re
from typing import Any, Dict, List


class BackendNodeAgent:
    """
    Backend Node Agent

    Reviews Express APIs, middlewares, and security.
    Detects performance problems and suggests improvements.
    """

    def __init__(self):
        self.security_patterns = self._load_security_patterns()
        self.performance_patterns = self._load_performance_patterns()

    def _load_security_patterns(self) -> List[Dict[str, str]]:
        """Load security vulnerability patterns"""
        return [
            {
                "name": "eval Usage",
                "pattern": r"\beval\s*\(",
                "description": "Dangerous eval() usage - code injection risk",
                "fix": "Avoid eval(), use JSON.parse() for JSON"
            },
            {
                "name": "SQL Injection",
                "pattern": r"query\s*\(\s*`[^`]*\$\{",
                "description": "Potential SQL injection with template literals",
                "fix": "Use parameterized queries with $1, $2 placeholders"
            },
            {
                "name": "NoSQL Injection",
                "pattern": r"find\s*\(\s*\{\s*\w+:\s*req\.(body|query|params)",
                "description": "Potential NoSQL injection",
                "fix": "Validate and sanitize input before querying"
            },
            {
                "name": "Hardcoded Secret",
                "pattern": r"(secret|password|api_key|apikey)\s*[:=]\s*['\"][^'\"]+['\"]",
                "description": "Hardcoded secret detected",
                "fix": "Use environment variables"
            },
            {
                "name": "Missing Helmet",
                "pattern": r"app\.use\s*\(\s*express\.(json|urlencoded)",
                "description": "Security headers might be missing",
                "fix": "Use helmet middleware for security headers"
            },
            {
                "name": "CORS Wildcard",
                "pattern": r"cors\s*\(\s*\{[^}]*origin:\s*['\"]?\*['\"]?",
                "description": "CORS allows all origins",
                "fix": "Specify allowed origins explicitly"
            },
            {
                "name": "Prototype Pollution",
                "pattern": r"Object\.assign\s*\(\s*\{\}\s*,\s*req\.(body|query)",
                "description": "Potential prototype pollution",
                "fix": "Validate input properties explicitly"
            }
        ]

    def _load_performance_patterns(self) -> List[Dict[str, str]]:
        """Load performance issue patterns"""
        return [
            {
                "name": "Sync File Operations",
                "pattern": r"(readFileSync|writeFileSync|existsSync)",
                "description": "Synchronous file operations block event loop",
                "fix": "Use async versions: readFile, writeFile"
            },
            {
                "name": "Missing Compression",
                "pattern": r"app\.listen\s*\(",
                "description": "Response compression might be missing",
                "fix": "Use compression middleware"
            },
            {
                "name": "Unbounded Query",
                "pattern": r"find\s*\(\s*\{?\s*\}?\s*\)(?!.*limit)",
                "description": "Query without limit - memory risk",
                "fix": "Always use pagination with limit/offset"
            },
            {
                "name": "Missing Caching",
                "pattern": r"router\.(get|post)\s*\(['\"]\/api",
                "description": "API endpoints might benefit from caching",
                "fix": "Implement Redis caching for frequent reads"
            }
        ]

    def process(self, task_description: str) -> Dict[str, Any]:
        """Process a Node.js backend analysis task"""
        result = {
            "agent": "backend_node",
            "task": task_description,
            "issues": [],
            "recommendations": [],
            "risks": [],
            "patches": [],
            "test_suggestions": []
        }

        # Analyze based on task
        result["issues"] = self._analyze_node_issues(task_description)
        result["recommendations"] = self._generate_recommendations()
        result["test_suggestions"] = self._suggest_tests()
        result["patches"] = self._generate_patches()
        result["risks"] = self._assess_risks(result["issues"])

        return result

    def _analyze_node_issues(self, description: str) -> List[Dict[str, Any]]:
        """Analyze for common Node.js issues"""
        issues = []

        # Express specific issues
        if "express" in description.lower() or "api" in description.lower():
            issues.extend([
                {
                    "type": "security",
                    "severity": "high",
                    "category": "middleware",
                    "message": "Verify security middleware is configured",
                    "suggestion": "Use helmet, cors, rate-limit middlewares"
                },
                {
                    "type": "best_practice",
                    "severity": "medium",
                    "category": "error_handling",
                    "message": "Check for centralized error handling",
                    "suggestion": "Implement express-async-errors and error middleware"
                },
                {
                    "type": "best_practice",
                    "severity": "medium",
                    "category": "validation",
                    "message": "Validate request input",
                    "suggestion": "Use Joi, Zod, or express-validator"
                }
            ])

        # Database issues
        if "postgres" in description.lower() or "database" in description.lower():
            issues.extend([
                {
                    "type": "performance",
                    "severity": "high",
                    "category": "connection_pool",
                    "message": "Use connection pooling",
                    "suggestion": "Configure pg Pool with appropriate size"
                },
                {
                    "type": "security",
                    "severity": "critical",
                    "category": "sql_injection",
                    "message": "Use parameterized queries",
                    "suggestion": "Never interpolate user input into SQL"
                }
            ])

        # Authentication issues
        if "auth" in description.lower():
            issues.extend([
                {
                    "type": "security",
                    "severity": "critical",
                    "category": "authentication",
                    "message": "Secure authentication implementation",
                    "suggestion": "Use bcrypt for passwords, JWT with short expiry"
                },
                {
                    "type": "security",
                    "severity": "high",
                    "category": "session",
                    "message": "Implement refresh token rotation",
                    "suggestion": "Use httpOnly cookies, rotate refresh tokens"
                }
            ])

        # General best practices
        issues.extend([
            {
                "type": "best_practice",
                "severity": "low",
                "category": "structure",
                "message": "Follow consistent project structure",
                "suggestion": "Use controllers, services, repositories pattern"
            },
            {
                "type": "best_practice",
                "severity": "medium",
                "category": "typescript",
                "message": "Consider TypeScript for type safety",
                "suggestion": "Migrate to TypeScript with strict mode"
            }
        ])

        return issues

    def _generate_recommendations(self) -> List[str]:
        """Generate Node.js recommendations"""
        return [
            "Use TypeScript for better type safety and developer experience",
            "Implement structured logging with pino or winston",
            "Use PM2 or similar for process management in production",
            "Implement graceful shutdown handling",
            "Use dotenv-safe for environment variable validation",
            "Set up health check endpoints for load balancers",
            "Implement request ID tracking for distributed tracing",
            "Use async/await consistently, avoid callback hell",
            "Configure ESLint with security plugins",
            "Set up pre-commit hooks with husky"
        ]

    def _suggest_tests(self) -> List[Dict[str, Any]]:
        """Suggest tests for Node.js code"""
        return [
            {
                "type": "unit",
                "framework": "Jest",
                "target": "Service functions",
                "example": """
describe('UserService', () => {
  let userService;
  let mockRepository;

  beforeEach(() => {
    mockRepository = {
      findById: jest.fn(),
      save: jest.fn()
    };
    userService = new UserService(mockRepository);
  });

  describe('getUser', () => {
    it('should return user when found', async () => {
      const expectedUser = { id: 1, email: 'test@example.com' };
      mockRepository.findById.mockResolvedValue(expectedUser);

      const result = await userService.getUser(1);

      expect(result).toEqual(expectedUser);
      expect(mockRepository.findById).toHaveBeenCalledWith(1);
    });

    it('should throw NotFoundError when user not found', async () => {
      mockRepository.findById.mockResolvedValue(null);

      await expect(userService.getUser(1))
        .rejects.toThrow(NotFoundError);
    });
  });
});
"""
            },
            {
                "type": "integration",
                "framework": "Supertest",
                "target": "API endpoints",
                "example": """
const request = require('supertest');
const app = require('../src/app');

describe('User API', () => {
  describe('GET /api/users/:id', () => {
    it('should return 200 and user data', async () => {
      const response = await request(app)
        .get('/api/users/1')
        .set('Authorization', 'Bearer valid-token')
        .expect('Content-Type', /json/)
        .expect(200);

      expect(response.body).toHaveProperty('id', 1);
      expect(response.body).toHaveProperty('email');
    });

    it('should return 404 for non-existent user', async () => {
      await request(app)
        .get('/api/users/9999')
        .set('Authorization', 'Bearer valid-token')
        .expect(404);
    });

    it('should return 401 without auth token', async () => {
      await request(app)
        .get('/api/users/1')
        .expect(401);
    });
  });
});
"""
            },
            {
                "type": "e2e",
                "framework": "Jest + Testcontainers",
                "target": "Full flow with database",
                "example": """
const { PostgreSqlContainer } = require('testcontainers');

describe('User Registration Flow', () => {
  let container;
  let app;

  beforeAll(async () => {
    container = await new PostgreSqlContainer().start();
    process.env.DATABASE_URL = container.getConnectionUri();
    app = require('../src/app');
    await runMigrations();
  });

  afterAll(async () => {
    await container.stop();
  });

  it('should register and login user', async () => {
    // Register
    const registerRes = await request(app)
      .post('/api/auth/register')
      .send({ email: 'new@example.com', password: 'SecurePass123!' })
      .expect(201);

    expect(registerRes.body).toHaveProperty('id');

    // Login
    const loginRes = await request(app)
      .post('/api/auth/login')
      .send({ email: 'new@example.com', password: 'SecurePass123!' })
      .expect(200);

    expect(loginRes.body).toHaveProperty('token');
  });
});
"""
            }
        ]

    def _generate_patches(self) -> List[Dict[str, str]]:
        """Generate code patches"""
        return [
            {
                "description": "Add security middleware configuration",
                "before": """
const express = require('express');
const app = express();

app.use(express.json());
""",
                "after": """
const express = require('express');
const helmet = require('helmet');
const cors = require('cors');
const rateLimit = require('express-rate-limit');

const app = express();

// Security middleware
app.use(helmet());
app.use(cors({
  origin: process.env.ALLOWED_ORIGINS?.split(',') || 'http://localhost:3000',
  credentials: true
}));
app.use(rateLimit({
  windowMs: 15 * 60 * 1000, // 15 minutes
  max: 100, // limit each IP to 100 requests per windowMs
  message: 'Too many requests, please try again later'
}));

app.use(express.json({ limit: '10kb' }));
"""
            },
            {
                "description": "Add centralized error handling",
                "before": """
app.get('/api/users/:id', async (req, res) => {
  try {
    const user = await userService.getUser(req.params.id);
    res.json(user);
  } catch (error) {
    res.status(500).json({ error: error.message });
  }
});
""",
                "after": """
// In app.js - after routes
app.use((err, req, res, next) => {
  const status = err.status || 500;
  const message = err.message || 'Internal Server Error';

  // Log error
  logger.error({
    status,
    message,
    stack: err.stack,
    requestId: req.id
  });

  // Don't leak stack traces in production
  res.status(status).json({
    error: {
      message,
      ...(process.env.NODE_ENV === 'development' && { stack: err.stack })
    }
  });
});

// In routes - use express-async-errors
require('express-async-errors');

app.get('/api/users/:id', async (req, res) => {
  const user = await userService.getUser(req.params.id);
  if (!user) {
    const error = new Error('User not found');
    error.status = 404;
    throw error;
  }
  res.json(user);
});
"""
            },
            {
                "description": "Implement parameterized PostgreSQL query",
                "before": """
const getUser = async (id) => {
  const result = await pool.query(`SELECT * FROM users WHERE id = ${id}`);
  return result.rows[0];
};
""",
                "after": """
const getUser = async (id) => {
  const result = await pool.query(
    'SELECT id, email, created_at FROM users WHERE id = $1',
    [id]
  );
  return result.rows[0];
};
"""
            }
        ]

    def _assess_risks(self, issues: List[Dict[str, Any]]) -> List[Dict[str, str]]:
        """Assess risks based on issues"""
        risks = []

        critical = [i for i in issues if i.get("severity") == "critical"]
        if critical:
            risks.append({
                "risk": f"{len(critical)} critical security issues",
                "impact": "Application vulnerable to attacks",
                "severity": "critical",
                "mitigation": "Fix immediately before deployment"
            })

        security_issues = [i for i in issues if i.get("type") == "security"]
        if len(security_issues) > 3:
            risks.append({
                "risk": "Multiple security concerns detected",
                "impact": "Increased attack surface",
                "severity": "high",
                "mitigation": "Conduct thorough security review"
            })

        return risks

    def analyze_code(self, code: str) -> List[Dict[str, Any]]:
        """Analyze actual Node.js code"""
        issues = []

        for pattern in self.security_patterns:
            if re.search(pattern["pattern"], code, re.IGNORECASE):
                issues.append({
                    "type": "security",
                    "severity": "high",
                    "name": pattern["name"],
                    "message": pattern["description"],
                    "suggestion": pattern["fix"]
                })

        for pattern in self.performance_patterns:
            if re.search(pattern["pattern"], code, re.IGNORECASE):
                issues.append({
                    "type": "performance",
                    "severity": "medium",
                    "name": pattern["name"],
                    "message": pattern["description"],
                    "suggestion": pattern["fix"]
                })

        return issues
