"""
Infra Agent - Infrastructure and deployment specialist
"""

from typing import Any, Dict, List


class InfraAgent:
    """
    Infra Agent

    Deploys containers, suggests scalable topologies,
    and manages infrastructure.
    """

    def __init__(self):
        self.architectures = self._load_architectures()
        self.scaling_patterns = self._load_scaling_patterns()

    def _load_architectures(self) -> Dict[str, Dict[str, Any]]:
        """Load infrastructure architecture patterns"""
        return {
            "single_server": {
                "name": "Single Server",
                "description": "All components on one server",
                "suitable_for": "MVP, small applications",
                "max_users": "< 1000",
                "components": ["App", "DB", "Cache on same server"],
                "pros": ["Simple", "Low cost", "Easy to manage"],
                "cons": ["Single point of failure", "Limited scalability"]
            },
            "three_tier": {
                "name": "Three-Tier Architecture",
                "description": "Separate web, app, and database tiers",
                "suitable_for": "Small to medium applications",
                "max_users": "< 10000",
                "components": {
                    "web_tier": "Load balancer + web servers",
                    "app_tier": "Application servers",
                    "data_tier": "Database cluster"
                },
                "pros": ["Better separation", "Can scale each tier", "More resilient"],
                "cons": ["More complex", "Higher cost"]
            },
            "microservices": {
                "name": "Microservices Architecture",
                "description": "Independent services with dedicated databases",
                "suitable_for": "Large, complex applications",
                "max_users": "Unlimited",
                "components": {
                    "api_gateway": "Entry point, routing",
                    "services": "Independent microservices",
                    "service_mesh": "Inter-service communication",
                    "data_stores": "Per-service databases",
                    "message_bus": "Async communication"
                },
                "pros": ["Highly scalable", "Independent deployment", "Technology flexibility"],
                "cons": ["Complex", "Operational overhead", "Distributed system challenges"]
            },
            "serverless": {
                "name": "Serverless Architecture",
                "description": "Event-driven functions, no server management",
                "suitable_for": "Event-driven, variable load",
                "components": {
                    "functions": "AWS Lambda, Azure Functions",
                    "api_gateway": "HTTP endpoints",
                    "managed_services": "DynamoDB, S3, etc."
                },
                "pros": ["Auto-scaling", "Pay per use", "No server management"],
                "cons": ["Cold starts", "Vendor lock-in", "Debugging complexity"]
            }
        }

    def _load_scaling_patterns(self) -> Dict[str, Dict[str, Any]]:
        """Load scaling patterns"""
        return {
            "horizontal": {
                "name": "Horizontal Scaling",
                "description": "Add more instances",
                "implementation": "Load balancer + auto-scaling group",
                "pros": ["Better fault tolerance", "Elastic", "No downtime"],
                "cons": ["Need stateless apps", "Load balancer overhead"],
                "best_for": "Web servers, API servers, stateless services"
            },
            "vertical": {
                "name": "Vertical Scaling",
                "description": "Increase instance size",
                "implementation": "Resize instance",
                "pros": ["Simple", "No code changes"],
                "cons": ["Downtime", "Upper limit", "Single point of failure"],
                "best_for": "Databases, legacy applications"
            },
            "database_read_replicas": {
                "name": "Database Read Replicas",
                "description": "Replicate database for read operations",
                "implementation": "Primary for writes, replicas for reads",
                "pros": ["Scales reads", "No code changes", "Backup benefit"],
                "cons": ["Replication lag", "Eventual consistency"],
                "best_for": "Read-heavy workloads"
            },
            "caching": {
                "name": "Caching Layer",
                "description": "Cache frequently accessed data",
                "implementation": "Redis, Memcached, CDN",
                "pros": ["Dramatic performance improvement", "Reduces load"],
                "cons": ["Cache invalidation complexity", "Additional infrastructure"],
                "best_for": "Any application with repeated data access"
            }
        }

    def process(self, task_description: str) -> Dict[str, Any]:
        """Process an infrastructure task"""
        result = {
            "agent": "infra",
            "task": task_description,
            "architecture_recommendation": {},
            "scaling_strategy": {},
            "deployment_plan": {},
            "recommendations": [],
            "risks": []
        }

        result["architecture_recommendation"] = self._recommend_architecture(task_description)
        result["scaling_strategy"] = self._define_scaling_strategy()
        result["deployment_plan"] = self._create_deployment_plan()
        result["recommendations"] = self._generate_recommendations()
        result["risks"] = self._assess_infrastructure_risks()

        return result

    def _recommend_architecture(self, description: str) -> Dict[str, Any]:
        """Recommend infrastructure architecture"""
        desc_lower = description.lower()

        # Determine scale
        if "microservice" in desc_lower or "large scale" in desc_lower:
            recommended = "microservices"
        elif "serverless" in desc_lower or "event" in desc_lower:
            recommended = "serverless"
        elif "medium" in desc_lower or "growing" in desc_lower:
            recommended = "three_tier"
        else:
            recommended = "three_tier"  # Default safe choice

        architecture = self.architectures[recommended]

        return {
            "recommended_architecture": architecture["name"],
            "description": architecture["description"],
            "suitable_for": architecture["suitable_for"],
            "components": architecture["components"],
            "pros": architecture["pros"],
            "cons": architecture["cons"],
            "estimated_costs": self._estimate_costs(recommended)
        }

    def _estimate_costs(self, architecture: str) -> Dict[str, str]:
        """Estimate infrastructure costs"""
        estimates = {
            "single_server": {
                "monthly": "$50-200",
                "breakdown": "1 server, 1 database instance"
            },
            "three_tier": {
                "monthly": "$500-2000",
                "breakdown": "Load balancer, 2-4 app servers, database cluster, cache"
            },
            "microservices": {
                "monthly": "$2000-10000+",
                "breakdown": "Kubernetes cluster, multiple services, databases, messaging, monitoring"
            },
            "serverless": {
                "monthly": "$100-1000 (variable)",
                "breakdown": "Function invocations, API Gateway, managed services"
            }
        }
        return estimates.get(architecture, {"monthly": "Unknown"})

    def _define_scaling_strategy(self) -> Dict[str, Any]:
        """Define comprehensive scaling strategy"""
        return {
            "application_tier": {
                "strategy": "horizontal",
                "implementation": {
                    "min_instances": 2,
                    "max_instances": 10,
                    "target_cpu": "70%",
                    "scale_up_policy": "Add 1 instance when CPU > 70% for 5 minutes",
                    "scale_down_policy": "Remove 1 instance when CPU < 30% for 10 minutes",
                    "cooldown": "5 minutes between scaling actions"
                },
                "health_checks": "HTTP /health endpoint, every 30s"
            },
            "database_tier": {
                "strategy": "vertical + read replicas",
                "implementation": {
                    "primary": "For all writes and consistent reads",
                    "read_replicas": "2-3 replicas for read scaling",
                    "connection_pooling": "PgBouncer with 100 connections",
                    "caching": "Redis for frequently accessed data"
                },
                "backup": "Daily snapshots, 30-day retention, cross-region replication"
            },
            "caching_tier": {
                "strategy": "Redis cluster",
                "implementation": {
                    "cluster_mode": "Enabled for high availability",
                    "nodes": "3 nodes minimum",
                    "eviction_policy": "allkeys-lru",
                    "ttl_strategy": "Based on data type"
                },
                "cache_patterns": {
                    "cache_aside": "For database queries",
                    "write_through": "For critical data",
                    "session_store": "For user sessions"
                }
            },
            "cdn": {
                "provider": "CloudFlare / AWS CloudFront",
                "cached_content": ["Static assets", "API responses (with cache headers)"],
                "ttl": "Static: 1 day, Dynamic: 5 minutes",
                "invalidation": "On deployment or manual trigger"
            }
        }

    def _create_deployment_plan(self) -> Dict[str, Any]:
        """Create infrastructure deployment plan"""
        return {
            "phases": [
                {
                    "phase": 1,
                    "name": "Foundation",
                    "duration": "1 week",
                    "tasks": [
                        "Set up cloud account and IAM",
                        "Create VPC and network architecture",
                        "Set up basic monitoring",
                        "Deploy bastion host for access"
                    ]
                },
                {
                    "phase": 2,
                    "name": "Core Infrastructure",
                    "duration": "2 weeks",
                    "tasks": [
                        "Deploy database cluster",
                        "Set up cache layer",
                        "Configure backup systems",
                        "Deploy application servers"
                    ]
                },
                {
                    "phase": 3,
                    "name": "Application Deployment",
                    "duration": "1 week",
                    "tasks": [
                        "Deploy application containers",
                        "Configure load balancer",
                        "Set up SSL certificates",
                        "Configure DNS"
                    ]
                },
                {
                    "phase": 4,
                    "name": "Optimization",
                    "duration": "Ongoing",
                    "tasks": [
                        "Implement auto-scaling",
                        "Set up comprehensive monitoring",
                        "Configure alerting",
                        "Performance tuning"
                    ]
                }
            ],
            "infrastructure_as_code": {
                "tool": "Terraform",
                "structure": {
                    "modules": ["network", "compute", "database", "monitoring"],
                    "environments": ["dev", "staging", "production"],
                    "state_management": "Remote backend (S3 + DynamoDB)"
                }
            }
        }

    def _generate_recommendations(self) -> List[str]:
        """Generate infrastructure recommendations"""
        return [
            "Use infrastructure as code for all resources",
            "Implement multi-AZ deployment for high availability",
            "Use auto-scaling for application tier",
            "Implement read replicas for database scaling",
            "Use CDN for static content delivery",
            "Implement comprehensive backup strategy",
            "Use managed services when possible",
            "Implement network segmentation and security groups",
            "Use bastion hosts or VPN for secure access",
            "Implement cost monitoring and optimization",
            "Use spot instances for non-critical workloads",
            "Implement disaster recovery plan"
        ]

    def _assess_infrastructure_risks(self) -> List[Dict[str, str]]:
        """Assess infrastructure risks"""
        return [
            {
                "risk": "Single availability zone",
                "impact": "Service outage on AZ failure",
                "severity": "critical",
                "mitigation": "Multi-AZ deployment"
            },
            {
                "risk": "No auto-scaling",
                "impact": "Cannot handle traffic spikes",
                "severity": "high",
                "mitigation": "Implement auto-scaling groups"
            },
            {
                "risk": "Manual infrastructure changes",
                "impact": "Inconsistent environments, drift",
                "severity": "medium",
                "mitigation": "Use infrastructure as code"
            },
            {
                "risk": "No backup strategy",
                "impact": "Data loss on failure",
                "severity": "critical",
                "mitigation": "Automated backups with retention policy"
            },
            {
                "risk": "Insufficient monitoring",
                "impact": "Late detection of issues",
                "severity": "high",
                "mitigation": "Comprehensive monitoring and alerting"
            }
        ]

    def generate_terraform_template(self, cloud_provider: str = "aws") -> str:
        """Generate Terraform template"""
        if cloud_provider == "aws":
            return """
# AWS Infrastructure Template

terraform {
  required_version = ">= 1.0"
  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~> 5.0"
    }
  }
  backend "s3" {
    bucket         = "my-terraform-state"
    key            = "prod/terraform.tfstate"
    region         = "us-east-1"
    encrypt        = true
    dynamodb_table = "terraform-lock"
  }
}

provider "aws" {
  region = var.aws_region
}

# VPC
module "vpc" {
  source = "terraform-aws-modules/vpc/aws"

  name = "${var.project_name}-vpc"
  cidr = "10.0.0.0/16"

  azs             = ["us-east-1a", "us-east-1b", "us-east-1c"]
  private_subnets = ["10.0.1.0/24", "10.0.2.0/24", "10.0.3.0/24"]
  public_subnets  = ["10.0.101.0/24", "10.0.102.0/24", "10.0.103.0/24"]

  enable_nat_gateway = true
  enable_vpn_gateway = false

  tags = {
    Environment = var.environment
    Project     = var.project_name
  }
}

# Security Group
resource "aws_security_group" "app" {
  name        = "${var.project_name}-app-sg"
  description = "Security group for application servers"
  vpc_id      = module.vpc.vpc_id

  ingress {
    from_port   = 443
    to_port     = 443
    protocol    = "tcp"
    cidr_blocks = ["0.0.0.0/0"]
  }

  egress {
    from_port   = 0
    to_port     = 0
    protocol    = "-1"
    cidr_blocks = ["0.0.0.0/0"]
  }
}

# RDS Database
resource "aws_db_instance" "main" {
  identifier     = "${var.project_name}-db"
  engine         = "postgres"
  engine_version = "15"
  instance_class = "db.t3.medium"

  allocated_storage     = 100
  max_allocated_storage = 500
  storage_encrypted     = true

  db_name  = var.db_name
  username = var.db_username
  password = var.db_password

  multi_az               = true
  db_subnet_group_name   = aws_db_subnet_group.main.name
  vpc_security_group_ids = [aws_security_group.db.id]

  backup_retention_period = 30
  backup_window           = "03:00-04:00"
  maintenance_window      = "sun:04:00-sun:05:00"

  enabled_cloudwatch_logs_exports = ["postgresql", "upgrade"]

  tags = {
    Environment = var.environment
  }
}

# ElastiCache Redis
resource "aws_elasticache_replication_group" "main" {
  replication_group_id       = "${var.project_name}-redis"
  replication_group_description = "Redis cluster for caching"

  engine               = "redis"
  engine_version       = "7.0"
  node_type            = "cache.t3.micro"
  num_cache_clusters   = 3
  parameter_group_name = "default.redis7"

  subnet_group_name  = aws_elasticache_subnet_group.main.name
  security_group_ids = [aws_security_group.redis.id]

  at_rest_encryption_enabled = true
  transit_encryption_enabled = true

  automatic_failover_enabled = true
}

# Variables
variable "aws_region" {
  default = "us-east-1"
}

variable "project_name" {
  description = "Project name"
}

variable "environment" {
  description = "Environment (dev/staging/prod)"
}
"""
        return "Cloud provider not supported"
