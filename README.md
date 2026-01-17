# GEB-EnterpriseDevColony 🏢🤖

**Enterprise Multiagent Colony for Software Development, Operations, Security, and Management**

A production-ready, autonomous multiagent system that orchestrates 16 specialized AI agents to handle complete software development lifecycle tasks including architecture, coding, testing, security, compliance, SRE, DevOps, and project management.

## 🌟 Features

### **Complete Enterprise Team Simulation**
- **16 Specialized Agents** covering all aspects of software development and operations
- **Autonomous Task Distribution** with intelligent routing and classification
- **Real-time Collaboration** between agents with shared memory
- **Production-Ready Code Generation** including patches, tests, and documentation

### **Tech Stacks Supported**
- ✅ **Java + Spring Boot** (Backend, Microservices)
- ✅ **Node.js + Express** (Backend APIs)
- ✅ **React** (Frontend)
- ✅ **PostgreSQL** (Database)
- ✅ **Docker + Kubernetes** (Infrastructure)
- ✅ **CI/CD Pipelines** (GitHub Actions, GitLab CI)

### **Compliance & Security**
- **OWASP Top 10** automated checking
- **ISO 27001** compliance auditing
- **MITRE ATT&CK** threat mapping
- **GDPR, SOC2, PCI-DSS** framework support
- **DevSecOps** pipeline integration
- **Cyber Defense** simulation (safe/modeled attacks)

### **Enterprise Features**
- **SLI/SLO/SLA** definitions and monitoring
- **Sprint Planning** and velocity tracking
- **Risk Assessment** and mitigation strategies
- **Roadmap Generation** with quarterly planning
- **Architecture Decision Records** (ADRs)
- **Memory Persistence** with approval workflows

---

## 📦 Architecture

```
enterprise_colony/
├── manager/               # Core orchestration
│   ├── agent_manager.py   # Central coordinator
│   ├── task_router.py     # Intelligent task routing
│   ├── memory.py          # Short/long-term memory
│   └── enterprise_governance.py  # Compliance rules
│
├── agents/                # 16 Specialized agents
│   ├── architect_agent.py
│   ├── backend_java_agent.py
│   ├── backend_node_agent.py
│   ├── frontend_react_agent.py
│   ├── database_agent.py
│   ├── qa_agent.py
│   ├── security_agent.py
│   ├── cyberdefense_agent.py
│   ├── compliance_agent.py
│   ├── sre_agent.py
│   ├── devops_agent.py
│   ├── infra_agent.py
│   ├── product_owner_agent.py
│   ├── scrum_master_agent.py
│   ├── project_manager_agent.py
│   └── integration_agent.py
│
├── skills/                # Analysis modules
│   ├── java_analyzer.py
│   ├── code_quality.py
│   ├── devsecops_rules.py
│   └── ...
│
├── integration/           # External integrations
│   ├── git_client.py
│   ├── patch_generator.py
│   └── ...
│
├── api/                   # REST API
│   ├── main.py           # FastAPI application
│   └── schemas.py        # Pydantic models
│
├── infra/                 # Infrastructure
│   ├── Dockerfile
│   ├── docker-compose.yml
│   └── requirements.txt
│
└── tests/                 # Unit tests
    ├── test_manager.py
    └── test_agents.py
```

---

## 🚀 Quick Start

### Prerequisites
- Python 3.11+
- Docker (optional, for containerized deployment)
- Git

### Installation

```bash
# Clone the repository
git clone <repository-url>
cd agente_desarrollo

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r enterprise_colony/infra/requirements.txt
```

### Running the API

```bash
# Start the API server
cd enterprise_colony
uvicorn api.main:app --reload --port 8000

# API will be available at:
# - Swagger UI: http://localhost:8000/api/docs
# - ReDoc: http://localhost:8000/api/redoc
```

### Using Docker

```bash
# Build and run with docker-compose
cd enterprise_colony/infra
docker-compose up -d

# Check logs
docker-compose logs -f colony-api

# Stop
docker-compose down
```

---

## 🖥️ Frontend Web Interface

GEB-EnterpriseDevColony now includes a modern React frontend for easy interaction with the multiagent colony.

### Features

- **🎯 Department Selector**: Specialized task routing with 4 preset departments
  - **Gestión de Proyectos**: Product Owner, Project Manager, Scrum Master
  - **Migración Legacy**: Architect, Backend Java, QA
  - **Auditoría de Seguridad**: Security, Cyber Defense, Compliance
  - **Automático**: AI-powered intelligent classification

- **📝 Task Creator**: Intuitive form to submit tasks with priority levels
- **📊 Task Results**: Real-time task monitoring with three views:
  - **Resumen**: Progress bar and subtask status
  - **Entregables**: Download reports (Markdown) and generated code
  - **Debug**: Full JSON response viewer

### Running the Frontend

```bash
# Navigate to frontend directory
cd frontend-colony

# Install dependencies
npm install

# Start dev server (proxies to backend on port 8000)
npm run dev

# Open browser at http://localhost:3000
```

### Technology Stack

- **React 18** with Vite
- **Tailwind CSS** for modern, dark-mode styling
- **Real-time polling** for task updates
- **Download endpoints** for deliverables

---

## 🎯 Department-Based Task Routing

The system now supports specialized department routing through the `metadata.department` field:

### Via API

```bash
# Management Department (Product Owner, PM, Scrum Master)
curl -X POST http://localhost:8000/colony/task \
  -H "Content-Type: application/json" \
  -d '{
    "description": "Create sprint plan and user stories for Q1 2024",
    "priority": "high",
    "metadata": {"department": "management"}
  }'

# Migration Department (Architect, Backend Java, QA)
curl -X POST http://localhost:8000/colony/task \
  -H "Content-Type: application/json" \
  -d '{
    "description": "Migrate legacy Spring Boot 2.x to 3.x",
    "priority": "critical",
    "metadata": {"department": "migration"}
  }'

# Security Audit Department (Security, Cyber Defense, Compliance)
curl -X POST http://localhost:8000/colony/task \
  -H "Content-Type: application/json" \
  -d '{
    "description": "Perform full security audit and compliance check",
    "priority": "high",
    "metadata": {"department": "security_audit"}
  }'
```

### Downloading Deliverables

```bash
# Download Markdown report
curl http://localhost:8000/colony/download/{task_id}/report -o report.md

# Download generated code
curl http://localhost:8000/colony/download/{task_id}/code -o code.java
```

---

## 📚 Usage Examples

### Submit a Task

```python
import asyncio
from enterprise_colony.manager.agent_manager import create_enterprise_colony
from enterprise_colony.manager.task_router import TaskPriority

async def main():
    # Initialize colony
    colony = create_enterprise_colony(memory_path="colony_memory.db")

    # Submit task
    task = await colony.submit_task(
        description="Audit my Spring Boot backend for security vulnerabilities",
        priority=TaskPriority.HIGH,
        metadata={"project": "my-api"}
    )

    print(f"Task ID: {task.id}")
    print(f"Assigned to {len(task.subtasks)} agents")

    # Get task report
    report = colony.get_task_report(task.id)
    print(f"Status: {report['task']['status']}")

asyncio.run(main())
```

### REST API Example

```bash
# Submit a task via API
curl -X POST http://localhost:8000/colony/task \
  -H "Content-Type: application/json" \
  -d '{
    "description": "Optimize PostgreSQL queries in my application",
    "priority": "high",
    "metadata": {"database": "users_db"}
  }'

# Get colony status
curl http://localhost:8000/colony/status

# Run compliance audit
curl -X POST http://localhost:8000/colony/audit/compliance
```

---

## 🤖 The 16 Specialized Agents

### **Development Agents**

| Agent | Responsibilities |
|-------|------------------|
| **Architect** | System design, patterns, architecture decisions, diagrams |
| **Backend Java** | Spring Boot review, JUnit tests, dependency injection |
| **Backend Node** | Express security, performance, middleware analysis |
| **Frontend React** | Hooks optimization, state management, component testing |
| **Database** | PostgreSQL optimization, indexes, migrations, normalization |

### **Quality & Security Agents**

| Agent | Responsibilities |
|-------|------------------|
| **QA** | Test coverage, unit/E2E tests, quality metrics |
| **Security** | OWASP Top 10, CVE scanning, DevSecOps rules |
| **CyberDefense** | Attack simulation (DDoS, injection), defense evaluation |
| **Compliance** | ISO 27001, GDPR, SOC2, audit reports |

### **Operations Agents**

| Agent | Responsibilities |
|-------|------------------|
| **SRE** | SLI/SLO/SLA, observability, incident runbooks |
| **DevOps** | CI/CD pipelines, Docker, Kubernetes manifests |
| **Infra** | Infrastructure planning, Terraform, scaling strategies |

### **Management Agents**

| Agent | Responsibilities |
|-------|------------------|
| **Product Owner** | User stories, acceptance criteria, backlog prioritization |
| **Scrum Master** | Sprint planning, velocity tracking, blocker identification |
| **Project Manager** | Roadmaps, risk assessment, resource planning |
| **Integration** | Patch generation, PR creation, code merging |

---

## 🔒 Security Features

- ✅ **OWASP Top 10** automated detection
- ✅ **Hardcoded secrets** scanning
- ✅ **Dependency vulnerability** checking
- ✅ **Container security** analysis
- ✅ **MITRE ATT&CK** technique mapping
- ✅ **Security headers** validation
- ✅ **Input validation** rules
- ✅ **SAFE attack simulations** (no real exploits)

---

## 📊 Observability & SRE

- **SLI/SLO Definitions**: Automated creation for APIs
- **Error Budget Calculation**: Track remaining allowable downtime
- **Burndown Rate Alerts**: Proactive SLO breach detection
- **Runbook Generation**: Incident response procedures
- **Capacity Planning**: Resource forecasting and scaling triggers

---

## 🧪 Testing

```bash
# Run all tests
pytest enterprise_colony/tests/ -v

# Run with coverage
pytest enterprise_colony/tests/ --cov=enterprise_colony --cov-report=html

# Run specific test file
pytest enterprise_colony/tests/test_manager.py -v
```

---

## 📖 API Documentation

Once the server is running, access:

- **Swagger UI**: http://localhost:8000/api/docs
- **ReDoc**: http://localhost:8000/api/redoc

### Key Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/colony/task` | Submit new task |
| GET | `/colony/status` | Get colony status |
| GET | `/colony/report/{task_id}` | Get task report |
| GET | `/colony/agents` | List all agents |
| POST | `/colony/sprint` | Create new sprint |
| POST | `/colony/patch` | Generate patches |
| GET | `/colony/memory` | Export memory |
| POST | `/colony/audit/compliance` | Run compliance audit |

---

## 🛠 Configuration

### Environment Variables

```bash
# .env file
COLONY_MEMORY_PATH=colony_memory.db
LOG_LEVEL=INFO
MAX_CONCURRENT_TASKS=10
```

### Memory Configuration

```python
from enterprise_colony.manager.agent_manager import EnterpriseAgentManager

manager = EnterpriseAgentManager(
    memory_path="./data/colony_memory.db",
    max_concurrent_tasks=10
)
```

---

## 📈 Performance

- **Async Task Processing**: Non-blocking concurrent agent execution
- **Memory Persistence**: SQLite with indexed queries
- **Connection Pooling**: Efficient resource management
- **Caching**: In-memory caching for frequent queries

---

## 🚦 Production Deployment

### Recommendations

1. **Use Environment Variables** for secrets
2. **Enable Monitoring**: Prometheus + Grafana
3. **Set Resource Limits**: CPU/Memory constraints
4. **Configure Logging**: Structured JSON logs
5. **Enable HTTPS**: TLS certificates
6. **Implement Rate Limiting**: Prevent abuse
7. **Backup Memory DB**: Regular SQLite backups
8. **Use Redis**: For distributed caching (optional)

### Kubernetes Deployment

```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: enterprise-colony
spec:
  replicas: 3
  selector:
    matchLabels:
      app: enterprise-colony
  template:
    metadata:
      labels:
        app: enterprise-colony
    spec:
      containers:
      - name: colony-api
        image: enterprise-colony:latest
        ports:
        - containerPort: 8000
        resources:
          requests:
            memory: "512Mi"
            cpu: "500m"
          limits:
            memory: "1Gi"
            cpu: "1000m"
```

---

## 🤝 Contributing

We welcome contributions! Please:

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests
5. Submit a pull request

---

## 📝 License

This project is licensed under the MIT License - see LICENSE file for details.

---

## 🙏 Acknowledgments

- Built with FastAPI, Python 3.11+
- Inspired by enterprise software development best practices
- Compliance frameworks: OWASP, ISO 27001, MITRE ATT&CK

---

## 📞 Support

For issues, questions, or contributions:
- GitHub Issues: [Create an issue]
- Documentation: See `/api/docs`
- Examples: Check `examples/` directory

---

## 🎯 Roadmap

- [ ] GraphQL API support
- [ ] LLM integration for natural language queries
- [ ] Advanced code analysis with AST parsing
- [ ] Real-time collaboration UI
- [ ] Plugin system for custom agents
- [ ] Multi-language support (Go, Rust, etc.)
- [ ] Integration with Jira/Linear/GitHub Projects

---

**Made with ❤️ for Enterprise Development Teams**
