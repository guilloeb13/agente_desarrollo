"""
Pydantic schemas for API requests and responses
"""

from pydantic import BaseModel, Field
from typing import Any, Dict, List, Optional
from datetime import datetime


class TaskSubmit(BaseModel):
    """Task submission request"""
    description: str = Field(..., min_length=1, max_length=5000)
    priority: str = Field(default="medium", pattern="^(low|medium|high|critical)$")
    metadata: Optional[Dict[str, Any]] = None


class TaskResponse(BaseModel):
    """Task response"""
    task_id: str
    description: str
    task_type: str
    priority: str
    status: str
    created_at: str
    subtasks: List[Dict[str, Any]]


class ColonyStatus(BaseModel):
    """Colony status response"""
    timestamp: str
    agents: Dict[str, Any]
    tasks: Dict[str, Any]
    memory: Dict[str, Any]
    governance: Dict[str, Any]


class AgentInfo(BaseModel):
    """Agent information"""
    agent_id: str
    type: str
    name: str
    description: str
    status: str
    tasks_completed: int


class SprintCreate(BaseModel):
    """Sprint creation request"""
    name: str = Field(..., min_length=1)
    goal: str = Field(..., min_length=1)
    tasks: List[str]
    duration_days: int = Field(default=14, ge=7, le=28)


class ComplianceAuditResponse(BaseModel):
    """Compliance audit response"""
    audit_id: str
    timestamp: str
    frameworks: Dict[str, Any]
    governance_report: Dict[str, Any]


class MemoryQuery(BaseModel):
    """Memory query request"""
    memory_type: Optional[str] = None
    category: Optional[str] = None
    agent_id: Optional[str] = None
    task_id: Optional[str] = None
    approved_only: bool = False


class MemoryExport(BaseModel):
    """Memory export response"""
    short_term: List[Dict[str, Any]]
    long_term: List[Dict[str, Any]]
    exported_at: str


class ErrorResponse(BaseModel):
    """Error response"""
    error: str
    detail: Optional[str] = None
    timestamp: str


class HealthResponse(BaseModel):
    """Health check response"""
    status: str
    version: str
    uptime_seconds: float
    agents_count: int
    tasks_count: int
