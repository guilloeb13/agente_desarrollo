"""
FastAPI Main Application - REST API for Enterprise Colony
"""

from fastapi import FastAPI, HTTPException, BackgroundTasks
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse, Response
from datetime import datetime
import time
from typing import Optional
import re

from .schemas import (
    TaskSubmit, TaskResponse, ColonyStatus, AgentInfo,
    SprintCreate, ComplianceAuditResponse, MemoryQuery,
    MemoryExport, ErrorResponse, HealthResponse
)
from ..manager.agent_manager import create_enterprise_colony
from ..manager.task_router import TaskPriority


# Initialize FastAPI app
app = FastAPI(
    title="GEB-EnterpriseDevColony API",
    description="Enterprise Multiagent Colony for Software Development",
    version="1.0.0",
    docs_url="/api/docs",
    redoc_url="/api/redoc"
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Configure appropriately in production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Global state
colony_manager = None
start_time = time.time()


@app.on_event("startup")
async def startup_event():
    """Initialize colony on startup"""
    global colony_manager
    colony_manager = create_enterprise_colony(memory_path="colony_memory.db")
    print("✅ Enterprise Colony initialized")


@app.on_event("shutdown")
async def shutdown_event():
    """Cleanup on shutdown"""
    global colony_manager
    if colony_manager:
        colony_manager.shutdown()
    print("👋 Enterprise Colony shutdown complete")


@app.get("/", tags=["Root"])
async def root():
    """Root endpoint"""
    return {
        "message": "GEB-EnterpriseDevColony API",
        "version": "1.0.0",
        "docs": "/api/docs"
    }


@app.get("/health", response_model=HealthResponse, tags=["Health"])
async def health_check():
    """Health check endpoint"""
    uptime = time.time() - start_time

    return HealthResponse(
        status="healthy",
        version="1.0.0",
        uptime_seconds=round(uptime, 2),
        agents_count=len(colony_manager._agents) if colony_manager else 0,
        tasks_count=len(colony_manager.task_router.tasks) if colony_manager else 0
    )


@app.post("/colony/task", response_model=TaskResponse, tags=["Tasks"])
async def submit_task(task: TaskSubmit, background_tasks: BackgroundTasks):
    """Submit a new task to the colony"""
    if not colony_manager:
        raise HTTPException(status_code=503, detail="Colony not initialized")

    try:
        priority_map = {
            "low": TaskPriority.LOW,
            "medium": TaskPriority.MEDIUM,
            "high": TaskPriority.HIGH,
            "critical": TaskPriority.CRITICAL
        }

        # Submit task (runs in background)
        created_task = await colony_manager.submit_task(
            description=task.description,
            priority=priority_map[task.priority],
            metadata=task.metadata or {}
        )

        return TaskResponse(
            task_id=created_task.id,
            description=created_task.description,
            task_type=created_task.task_type,
            priority=created_task.priority.value,
            status=created_task.status.value,
            created_at=created_task.created_at,
            subtasks=[
                {
                    "id": st.id,
                    "agent_type": st.agent_type,
                    "description": st.description,
                    "status": st.status.value
                }
                for st in created_task.subtasks
            ]
        )

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/colony/status", response_model=ColonyStatus, tags=["Colony"])
async def get_colony_status():
    """Get current colony status"""
    if not colony_manager:
        raise HTTPException(status_code=503, detail="Colony not initialized")

    try:
        status = colony_manager.get_colony_status()
        return ColonyStatus(**status)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/colony/report/{task_id}", tags=["Tasks"])
async def get_task_report(task_id: str):
    """Get detailed report for a task"""
    if not colony_manager:
        raise HTTPException(status_code=503, detail="Colony not initialized")

    try:
        report = colony_manager.get_task_report(task_id)
        if not report:
            raise HTTPException(status_code=404, detail="Task not found")
        return report
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/colony/agents", response_model=List[AgentInfo], tags=["Agents"])
async def get_agents():
    """Get all registered agents"""
    if not colony_manager:
        raise HTTPException(status_code=503, detail="Colony not initialized")

    try:
        agents = colony_manager.get_all_agents()
        return [AgentInfo(**agent) for agent in agents]
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/colony/sprint", tags=["Agile"])
async def create_sprint(sprint: SprintCreate):
    """Create a new sprint"""
    if not colony_manager:
        raise HTTPException(status_code=503, detail="Colony not initialized")

    try:
        created_sprint = colony_manager.create_sprint(
            name=sprint.name,
            goal=sprint.goal,
            tasks=sprint.tasks,
            duration_days=sprint.duration_days
        )
        return created_sprint
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/colony/patch", tags=["Integration"])
async def generate_patch(task_id: str):
    """Generate patches for a completed task"""
    if not colony_manager:
        raise HTTPException(status_code=503, detail="Colony not initialized")

    try:
        report = colony_manager.get_task_report(task_id)
        if not report:
            raise HTTPException(status_code=404, detail="Task not found")

        # Extract patches from agent results
        patches = []
        if report.get("result") and report["result"].get("agent_reports"):
            for agent_type, agent_result in report["result"]["agent_reports"].items():
                if "patches" in agent_result:
                    patches.extend(agent_result["patches"])

        return {
            "task_id": task_id,
            "patches": patches,
            "total_patches": len(patches)
        }

    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/colony/memory", response_model=MemoryExport, tags=["Memory"])
async def export_memory(query: Optional[str] = None):
    """Export colony memory"""
    if not colony_manager:
        raise HTTPException(status_code=503, detail="Colony not initialized")

    try:
        memory_export = colony_manager.memory.export_to_json()
        return MemoryExport(**memory_export)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/colony/audit/compliance", response_model=ComplianceAuditResponse, tags=["Compliance"])
async def run_compliance_audit():
    """Run full compliance audit"""
    if not colony_manager:
        raise HTTPException(status_code=503, detail="Colony not initialized")

    try:
        audit_results = await colony_manager.run_compliance_audit()
        return ComplianceAuditResponse(**audit_results)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/colony/memory/{memory_id}/approve", tags=["Memory"])
async def approve_memory(memory_id: str):
    """Approve a memory entry (human validation)"""
    if not colony_manager:
        raise HTTPException(status_code=503, detail="Colony not initialized")

    try:
        success = colony_manager.approve_decision(memory_id)
        if not success:
            raise HTTPException(status_code=404, detail="Memory entry not found")

        return {"message": "Memory approved", "memory_id": memory_id}
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/colony/download/{task_id}/{file_type}", tags=["Downloads"])
async def download_deliverable(task_id: str, file_type: str):
    """
    Download deliverables for a task

    Args:
        task_id: Task identifier
        file_type: Type of file to download ('report' or 'code')
    """
    if not colony_manager:
        raise HTTPException(status_code=503, detail="Colony not initialized")

    if file_type not in ["report", "code"]:
        raise HTTPException(status_code=400, detail="file_type must be 'report' or 'code'")

    try:
        report = colony_manager.get_task_report(task_id)
        if not report:
            raise HTTPException(status_code=404, detail="Task not found")

        result = report.get("result", {})

        if file_type == "report":
            # Generate Markdown report
            markdown_content = f"# Reporte de Tarea - {task_id}\n\n"
            markdown_content += f"## Descripción\n{report.get('description', 'N/A')}\n\n"
            markdown_content += f"## Estado\n{report.get('status', 'N/A')}\n\n"
            markdown_content += f"## Tipo de Tarea\n{report.get('task_type', 'N/A')}\n\n"

            # Add risks if present
            if result.get("risks"):
                markdown_content += "## Tabla de Riesgos\n\n"
                markdown_content += "| Riesgo | Severidad | Descripción |\n"
                markdown_content += "|--------|-----------|-------------|\n"
                for risk in result.get("risks", []):
                    markdown_content += f"| {risk.get('name', 'N/A')} | {risk.get('severity', 'N/A')} | {risk.get('description', 'N/A')} |\n"
                markdown_content += "\n"

            # Add user stories if present
            if result.get("user_stories"):
                markdown_content += "## Historias de Usuario\n\n"
                for i, story in enumerate(result.get("user_stories", []), 1):
                    markdown_content += f"{i}. **{story.get('title', 'N/A')}**\n"
                    markdown_content += f"   - {story.get('description', 'N/A')}\n\n"

            # Add agent reports
            if result.get("agent_reports"):
                markdown_content += "## Reportes de Agentes\n\n"
                for agent_type, agent_result in result.get("agent_reports", {}).items():
                    markdown_content += f"### {agent_type}\n\n"
                    if isinstance(agent_result, dict):
                        for key, value in agent_result.items():
                            markdown_content += f"- **{key}**: {value}\n"
                    else:
                        markdown_content += f"{agent_result}\n"
                    markdown_content += "\n"

            return Response(
                content=markdown_content,
                media_type="text/markdown",
                headers={
                    "Content-Disposition": f"attachment; filename=reporte_{task_id[:8]}.md"
                }
            )

        elif file_type == "code":
            # Extract code from patches and agent reports
            code_content = []
            file_extension = "txt"

            # Check patches
            if result.get("patches"):
                for patch in result.get("patches", []):
                    if isinstance(patch, dict):
                        code_content.append(patch.get("code", str(patch)))
                    else:
                        code_content.append(str(patch))

            # Check agent reports for code blocks
            if result.get("agent_reports"):
                for agent_type, agent_result in result.get("agent_reports", {}).items():
                    if isinstance(agent_result, dict):
                        # Look for code in various fields
                        for key in ["code", "patches", "implementation", "solution"]:
                            if key in agent_result:
                                value = agent_result[key]
                                if isinstance(value, list):
                                    code_content.extend([str(v) for v in value])
                                else:
                                    code_content.append(str(value))

            # Join all code
            full_code = "\n\n".join(code_content) if code_content else "// No se encontró código generado"

            # Detect file extension based on content
            if "class " in full_code and ("public " in full_code or "private " in full_code):
                file_extension = "java"
            elif "import React" in full_code or "const " in full_code or "function " in full_code:
                file_extension = "jsx" if "React" in full_code else "js"
            elif "def " in full_code or "import " in full_code:
                file_extension = "py"
            elif "CREATE TABLE" in full_code or "SELECT " in full_code:
                file_extension = "sql"

            return Response(
                content=full_code,
                media_type="text/plain",
                headers={
                    "Content-Disposition": f"attachment; filename=codigo_{task_id[:8]}.{file_extension}"
                }
            )

    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.exception_handler(Exception)
async def global_exception_handler(request, exc):
    """Global exception handler"""
    return JSONResponse(
        status_code=500,
        content=ErrorResponse(
            error="Internal server error",
            detail=str(exc),
            timestamp=datetime.utcnow().isoformat()
        ).dict()
    )


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
