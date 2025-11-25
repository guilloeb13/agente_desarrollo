"""
DevOps Agent - CI/CD and automation specialist
"""

from typing import Any, Dict, List


class DevOpsAgent:
    """
    DevOps Agent

    Creates CI/CD pipelines, generates Dockerfiles and docker-compose,
    and automates releases.
    """

    def __init__(self):
        self.pipeline_templates = self._load_pipeline_templates()
        self.docker_best_practices = self._load_docker_best_practices()

    def _load_pipeline_templates(self) -> Dict[str, str]:
        """Load CI/CD pipeline templates"""
        return {
            "github_actions": """
name: CI/CD Pipeline

on:
  push:
    branches: [ main, develop ]
  pull_request:
    branches: [ main ]

env:
  NODE_VERSION: '20'
  JAVA_VERSION: '17'

jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4

      - name: Set up Node.js
        uses: actions/setup-node@v4
        with:
          node-version: ${{ env.NODE_VERSION }}
          cache: 'npm'

      - name: Install dependencies
        run: npm ci

      - name: Run linting
        run: npm run lint

      - name: Run tests
        run: npm test -- --coverage

      - name: Upload coverage
        uses: codecov/codecov-action@v3
        with:
          files: ./coverage/lcov.info

  security-scan:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4

      - name: Run Trivy vulnerability scanner
        uses: aquasecurity/trivy-action@master
        with:
          scan-type: 'fs'
          scan-ref: '.'
          format: 'sarif'
          output: 'trivy-results.sarif'

      - name: Upload Trivy results to GitHub Security
        uses: github/codeql-action/upload-sarif@v2
        with:
          sarif_file: 'trivy-results.sarif'

  build:
    needs: [test, security-scan]
    runs-on: ubuntu-latest
    if: github.event_name == 'push'
    steps:
      - uses: actions/checkout@v4

      - name: Set up Docker Buildx
        uses: docker/setup-buildx-action@v3

      - name: Log in to Container Registry
        uses: docker/login-action@v3
        with:
          registry: ghcr.io
          username: ${{ github.actor }}
          password: ${{ secrets.GITHUB_TOKEN }}

      - name: Extract metadata
        id: meta
        uses: docker/metadata-action@v5
        with:
          images: ghcr.io/${{ github.repository }}
          tags: |
            type=ref,event=branch
            type=sha,prefix={{branch}}-

      - name: Build and push
        uses: docker/build-push-action@v5
        with:
          context: .
          push: true
          tags: ${{ steps.meta.outputs.tags }}
          labels: ${{ steps.meta.outputs.labels }}
          cache-from: type=gha
          cache-to: type=gha,mode=max

  deploy-staging:
    needs: build
    runs-on: ubuntu-latest
    if: github.ref == 'refs/heads/develop'
    environment:
      name: staging
      url: https://staging.example.com
    steps:
      - name: Deploy to staging
        run: |
          echo "Deploying to staging environment"
          # Add your deployment commands here

  deploy-production:
    needs: build
    runs-on: ubuntu-latest
    if: github.ref == 'refs/heads/main'
    environment:
      name: production
      url: https://example.com
    steps:
      - name: Deploy to production
        run: |
          echo "Deploying to production environment"
          # Add your deployment commands here
""",
            "gitlab_ci": """
stages:
  - test
  - security
  - build
  - deploy

variables:
  DOCKER_IMAGE: $CI_REGISTRY_IMAGE:$CI_COMMIT_SHA
  NODE_VERSION: "20"

.node_template: &node_setup
  image: node:${NODE_VERSION}
  before_script:
    - npm ci

test:unit:
  <<: *node_setup
  stage: test
  script:
    - npm run lint
    - npm test -- --coverage
  coverage: '/Statements\\s*:\\s*(\\d+\\.\\d+)%/'
  artifacts:
    reports:
      coverage_report:
        coverage_format: cobertura
        path: coverage/cobertura-coverage.xml

security:dependency-scan:
  stage: security
  image: node:${NODE_VERSION}
  script:
    - npm audit --audit-level=moderate
  allow_failure: true

security:sast:
  stage: security
  image: returntocorp/semgrep
  script:
    - semgrep --config=auto --json --output=sast-report.json .
  artifacts:
    reports:
      sast: sast-report.json

build:docker:
  stage: build
  image: docker:24
  services:
    - docker:24-dind
  script:
    - docker login -u $CI_REGISTRY_USER -p $CI_REGISTRY_PASSWORD $CI_REGISTRY
    - docker build -t $DOCKER_IMAGE .
    - docker push $DOCKER_IMAGE
  only:
    - main
    - develop

deploy:staging:
  stage: deploy
  image: alpine/helm:latest
  script:
    - helm upgrade --install myapp ./charts/myapp
        --namespace staging
        --set image.tag=$CI_COMMIT_SHA
  environment:
    name: staging
    url: https://staging.example.com
  only:
    - develop

deploy:production:
  stage: deploy
  image: alpine/helm:latest
  script:
    - helm upgrade --install myapp ./charts/myapp
        --namespace production
        --set image.tag=$CI_COMMIT_SHA
  environment:
    name: production
    url: https://example.com
  when: manual
  only:
    - main
"""
        }

    def _load_docker_best_practices(self) -> List[str]:
        """Load Docker best practices"""
        return [
            "Use official base images",
            "Use specific tags, not 'latest'",
            "Use multi-stage builds to reduce size",
            "Run as non-root user",
            "Use .dockerignore to exclude files",
            "Minimize layers by combining commands",
            "Leverage build cache effectively",
            "Use COPY instead of ADD unless needed",
            "Set health checks",
            "Don't install unnecessary packages"
        ]

    def process(self, task_description: str) -> Dict[str, Any]:
        """Process a DevOps task"""
        result = {
            "agent": "devops",
            "task": task_description,
            "ci_cd_pipeline": None,
            "docker_configuration": {},
            "deployment_strategy": {},
            "recommendations": [],
            "risks": []
        }

        if "github" in task_description.lower():
            result["ci_cd_pipeline"] = self.pipeline_templates["github_actions"]
        elif "gitlab" in task_description.lower():
            result["ci_cd_pipeline"] = self.pipeline_templates["gitlab_ci"]
        else:
            result["ci_cd_pipeline"] = self.pipeline_templates["github_actions"]

        result["docker_configuration"] = self._generate_docker_config(task_description)
        result["deployment_strategy"] = self._define_deployment_strategy()
        result["recommendations"] = self._generate_recommendations()
        result["risks"] = self._assess_devops_risks()

        return result

    def _generate_docker_config(self, description: str) -> Dict[str, str]:
        """Generate Docker configuration"""
        config = {}

        # Dockerfile for Node.js
        if "node" in description.lower() or "express" in description.lower():
            config["Dockerfile"] = """# Multi-stage build for Node.js application
FROM node:20-alpine AS builder

WORKDIR /app

# Copy package files
COPY package*.json ./

# Install dependencies
RUN npm ci --only=production && \\
    npm cache clean --force

# Copy application code
COPY . .

# Build if needed (e.g., TypeScript)
# RUN npm run build

# Production stage
FROM node:20-alpine

# Create non-root user
RUN addgroup -g 1001 -S nodejs && \\
    adduser -S nodejs -u 1001

WORKDIR /app

# Copy from builder
COPY --from=builder --chown=nodejs:nodejs /app/node_modules ./node_modules
COPY --from=builder --chown=nodejs:nodejs /app/package*.json ./
COPY --from=builder --chown=nodejs:nodejs /app/src ./src

# Switch to non-root user
USER nodejs

# Expose port
EXPOSE 3000

# Health check
HEALTHCHECK --interval=30s --timeout=3s --start-period=5s --retries=3 \\
    CMD node healthcheck.js

# Start application
CMD ["node", "src/index.js"]
"""

        # Dockerfile for Java/Spring Boot
        if "java" in description.lower() or "spring" in description.lower():
            config["Dockerfile"] = """# Multi-stage build for Spring Boot application
FROM maven:3.9-eclipse-temurin-17 AS builder

WORKDIR /app

# Copy pom.xml first for dependency caching
COPY pom.xml .
RUN mvn dependency:go-offline

# Copy source and build
COPY src ./src
RUN mvn clean package -DskipTests

# Production stage
FROM eclipse-temurin:17-jre-alpine

# Create non-root user
RUN addgroup -g 1001 spring && \\
    adduser -S spring -u 1001 -G spring

WORKDIR /app

# Copy JAR from builder
COPY --from=builder --chown=spring:spring /app/target/*.jar app.jar

# Switch to non-root user
USER spring

# Expose port
EXPOSE 8080

# Health check
HEALTHCHECK --interval=30s --timeout=3s --start-period=40s --retries=3 \\
    CMD wget --no-verbose --tries=1 --spider http://localhost:8080/actuator/health || exit 1

# JVM options for containerized environment
ENV JAVA_OPTS="-XX:+UseContainerSupport -XX:MaxRAMPercentage=75.0"

# Start application
ENTRYPOINT ["sh", "-c", "java $JAVA_OPTS -jar app.jar"]
"""

        # Docker Compose
        config["docker-compose.yml"] = """version: '3.8'

services:
  app:
    build:
      context: .
      dockerfile: Dockerfile
    ports:
      - "3000:3000"
    environment:
      NODE_ENV: production
      DATABASE_URL: postgres://user:password@db:5432/myapp
      REDIS_URL: redis://redis:6379
    depends_on:
      db:
        condition: service_healthy
      redis:
        condition: service_started
    networks:
      - app-network
    restart: unless-stopped
    healthcheck:
      test: ["CMD", "wget", "--spider", "-q", "http://localhost:3000/health"]
      interval: 30s
      timeout: 3s
      retries: 3
      start_period: 40s

  db:
    image: postgres:15-alpine
    environment:
      POSTGRES_USER: user
      POSTGRES_PASSWORD: password
      POSTGRES_DB: myapp
    volumes:
      - postgres-data:/var/lib/postgresql/data
    networks:
      - app-network
    restart: unless-stopped
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -U user"]
      interval: 10s
      timeout: 3s
      retries: 3

  redis:
    image: redis:7-alpine
    command: redis-server --appendonly yes
    volumes:
      - redis-data:/data
    networks:
      - app-network
    restart: unless-stopped

networks:
  app-network:
    driver: bridge

volumes:
  postgres-data:
  redis-data:
"""

        # .dockerignore
        config[".dockerignore"] = """# Dependencies
node_modules/
npm-debug.log*

# Testing
coverage/
.nyc_output/

# Environment
.env
.env.local
.env.*.local

# Git
.git/
.gitignore

# IDE
.vscode/
.idea/
*.swp
*.swo

# OS
.DS_Store
Thumbs.db

# Build
dist/
build/
target/

# Documentation
*.md
docs/

# CI/CD
.github/
.gitlab-ci.yml
"""

        return config

    def _define_deployment_strategy(self) -> Dict[str, Any]:
        """Define deployment strategy"""
        return {
            "strategies": {
                "blue_green": {
                    "description": "Two identical environments, switch traffic instantly",
                    "pros": ["Instant rollback", "Zero downtime", "Full testing before switch"],
                    "cons": ["Double resources", "Database migrations tricky"],
                    "use_case": "Critical services requiring instant rollback"
                },
                "canary": {
                    "description": "Gradual rollout to subset of users",
                    "pros": ["Minimal blast radius", "Real traffic testing", "Easy rollback"],
                    "cons": ["Complex routing", "Longer deployment time"],
                    "use_case": "Large user base, want to test with real traffic",
                    "rollout_plan": "1% → 10% → 50% → 100%"
                },
                "rolling": {
                    "description": "Update instances one by one",
                    "pros": ["No extra resources", "Simple", "Gradual"],
                    "cons": ["Mixed versions running", "Slower rollback"],
                    "use_case": "Standard deployments with good test coverage"
                }
            },
            "recommended": "canary",
            "rollback_plan": {
                "automated": "Rollback if error rate > 5% for 5 minutes",
                "manual": "On-call engineer can trigger immediate rollback",
                "procedure": [
                    "1. Detect issue (automated alerts or manual)",
                    "2. Stop deployment immediately",
                    "3. Route 100% traffic to previous version",
                    "4. Verify metrics return to normal",
                    "5. Investigate root cause"
                ]
            }
        }

    def _generate_recommendations(self) -> List[str]:
        """Generate DevOps recommendations"""
        return [
            "Implement automated CI/CD pipeline for all services",
            "Use infrastructure as code (Terraform, CloudFormation)",
            "Implement automated testing at all levels",
            "Use container orchestration (Kubernetes, ECS)",
            "Implement secrets management (Vault, AWS Secrets Manager)",
            "Use GitOps for deployment automation",
            "Implement automated rollback on failures",
            "Use feature flags for gradual rollouts",
            "Implement comprehensive logging and monitoring",
            "Regular security scanning in pipeline",
            "Implement deployment gates and approvals",
            "Use immutable infrastructure"
        ]

    def _assess_devops_risks(self) -> List[Dict[str, str]]:
        """Assess DevOps risks"""
        return [
            {
                "risk": "Manual deployment process",
                "impact": "Human errors, inconsistent deployments",
                "severity": "high",
                "mitigation": "Implement automated CI/CD"
            },
            {
                "risk": "No rollback plan",
                "impact": "Extended downtime on bad deployment",
                "severity": "critical",
                "mitigation": "Implement automated rollback mechanisms"
            },
            {
                "risk": "Insufficient testing in pipeline",
                "impact": "Bugs reach production",
                "severity": "high",
                "mitigation": "Add comprehensive test suites"
            },
            {
                "risk": "Secrets in code/config",
                "impact": "Security breach",
                "severity": "critical",
                "mitigation": "Use secrets management service"
            }
        ]

    def generate_kubernetes_manifests(self, app_name: str) -> Dict[str, str]:
        """Generate Kubernetes manifests"""
        return {
            "deployment.yaml": f"""apiVersion: apps/v1
kind: Deployment
metadata:
  name: {app_name}
  labels:
    app: {app_name}
spec:
  replicas: 3
  strategy:
    type: RollingUpdate
    rollingUpdate:
      maxSurge: 1
      maxUnavailable: 0
  selector:
    matchLabels:
      app: {app_name}
  template:
    metadata:
      labels:
        app: {app_name}
    spec:
      securityContext:
        runAsNonRoot: true
        runAsUser: 1001
      containers:
      - name: {app_name}
        image: {app_name}:latest
        imagePullPolicy: Always
        ports:
        - containerPort: 3000
          name: http
        env:
        - name: NODE_ENV
          value: production
        envFrom:
        - secretRef:
            name: {app_name}-secrets
        resources:
          requests:
            memory: "256Mi"
            cpu: "250m"
          limits:
            memory: "512Mi"
            cpu: "500m"
        livenessProbe:
          httpGet:
            path: /health
            port: 3000
          initialDelaySeconds: 30
          periodSeconds: 10
        readinessProbe:
          httpGet:
            path: /ready
            port: 3000
          initialDelaySeconds: 5
          periodSeconds: 5
""",
            "service.yaml": f"""apiVersion: v1
kind: Service
metadata:
  name: {app_name}
  labels:
    app: {app_name}
spec:
  type: ClusterIP
  ports:
  - port: 80
    targetPort: 3000
    protocol: TCP
    name: http
  selector:
    app: {app_name}
""",
            "ingress.yaml": f"""apiVersion: networking.k8s.io/v1
kind: Ingress
metadata:
  name: {app_name}
  annotations:
    kubernetes.io/ingress.class: nginx
    cert-manager.io/cluster-issuer: letsencrypt-prod
spec:
  tls:
  - hosts:
    - {app_name}.example.com
    secretName: {app_name}-tls
  rules:
  - host: {app_name}.example.com
    http:
      paths:
      - path: /
        pathType: Prefix
        backend:
          service:
            name: {app_name}
            port:
              number: 80
"""
        }
