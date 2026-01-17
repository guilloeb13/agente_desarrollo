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
    Download task deliverables (report or code)

    Args:
        task_id: ID of the task
        file_type: Type of file ('report' or 'code')

    Returns:
        File download response
    """
    if not colony_manager:
        raise HTTPException(status_code=503, detail="Colony not initialized")

    if file_type not in ["report", "code"]:
        raise HTTPException(status_code=400, detail="file_type must be 'report' or 'code'")

    try:
        report = colony_manager.get_task_report(task_id)
        if not report:
            raise HTTPException(status_code=404, detail="Task not found")

        task_data = report.get("task", {})
        result_data = report.get("result", {})
        agent_reports = result_data.get("agent_reports", {})

        if file_type == "report":
            # Generate Markdown report
            content = f"# Reporte de Tarea\n\n"
            content += f"**ID:** {task_id}\n\n"
            content += f"**Descripción:** {task_data.get('description', 'N/A')}\n\n"
            content += f"**Estado:** {task_data.get('status', 'N/A')}\n\n"
            content += f"**Tipo:** {task_data.get('task_type', 'N/A')}\n\n"
            content += f"**Progreso:** {task_data.get('progress', 0)}%\n\n"
            content += "---\n\n"

            # Add risks if available
            risks = result_data.get("risks", [])
            if risks:
                content += "## 🚨 Riesgos Identificados\n\n"
                content += "| Riesgo | Severidad | Impacto | Mitigación |\n"
                content += "|--------|-----------|---------|------------|\n"
                for risk in risks[:10]:  # Limit to first 10
                    risk_name = risk.get("risk", "N/A")
                    severity = risk.get("severity", "N/A")
                    impact = risk.get("impact", "N/A")
                    mitigation = risk.get("mitigation", "N/A")
                    content += f"| {risk_name} | {severity} | {impact} | {mitigation} |\n"
                content += "\n"

            # Add user stories if available
            user_stories = []
            for agent_type, agent_result in agent_reports.items():
                if "user_stories" in agent_result:
                    user_stories.extend(agent_result.get("user_stories", []))

            if user_stories:
                content += "## 📋 Historias de Usuario\n\n"
                for i, story in enumerate(user_stories[:10], 1):
                    story_id = story.get("id", f"US-{i}")
                    title = story.get("title", "Sin título")
                    story_text = story.get("story", "N/A")
                    priority = story.get("priority", "medium")

                    content += f"### {story_id}: {title}\n\n"
                    content += f"**Historia:** {story_text}\n\n"
                    content += f"**Prioridad:** {priority}\n\n"

                    if "acceptance_criteria" in story:
                        content += "**Criterios de Aceptación:**\n\n"
                        for criterion in story["acceptance_criteria"]:
                            content += f"- {criterion}\n"
                        content += "\n"

            # Add recommendations
            recommendations = result_data.get("recommendations", [])
            if recommendations:
                content += "## 💡 Recomendaciones\n\n"
                for rec in recommendations[:15]:
                    content += f"- {rec}\n"
                content += "\n"

            # Add agent reports summary
            if agent_reports:
                content += "## 🤖 Resumen por Agente\n\n"
                for agent_type, agent_result in agent_reports.items():
                    content += f"### {agent_type.replace('_', ' ').title()}\n\n"
                    if "recommendations" in agent_result and agent_result["recommendations"]:
                        content += "**Recomendaciones:**\n"
                        for rec in agent_result["recommendations"][:5]:
                            content += f"- {rec}\n"
                    content += "\n"

            filename = f"reporte_{task_id[:8]}.md"
            return Response(
                content=content,
                media_type="text/markdown",
                headers={
                    "Content-Disposition": f"attachment; filename={filename}"
                }
            )

        elif file_type == "code":
            # Generate code file
            code_content = ""
            detected_extension = "txt"

            # Extract code from patches
            if "patches" in result_data and result_data["patches"]:
                for patch in result_data["patches"]:
                    if "diff" in patch:
                        code_content += f"# {patch.get('description', 'Patch')}\n"
                        code_content += patch["diff"] + "\n\n"
                    elif "code" in patch:
                        code_content += patch["code"] + "\n\n"
                    elif "after" in patch:
                        code_content += f"# {patch.get('description', 'Code')}\n"
                        code_content += patch["after"] + "\n\n"

            # Extract code from agent reports
            for agent_type, agent_result in agent_reports.items():
                if "patches" in agent_result:
                    for patch in agent_result["patches"]:
                        if "diff" in patch:
                            code_content += f"# From {agent_type}: {patch.get('description', '')}\n"
                            code_content += patch["diff"] + "\n\n"
                        elif "code" in patch:
                            code_content += f"# From {agent_type}\n"
                            code_content += patch["code"] + "\n\n"
                        elif "after" in patch:
                            code_content += f"# From {agent_type}: {patch.get('description', '')}\n"
                            code_content += patch["after"] + "\n\n"

            if not code_content:
                code_content = "# No se encontró código generado para esta tarea\n"
                code_content += f"# Tarea ID: {task_id}\n"
                code_content += f"# Estado: {task_data.get('status', 'N/A')}\n"

            # Detect language/extension from content
            if "class" in code_content and ("public" in code_content or "private" in code_content):
                if "@" in code_content or "import java" in code_content:
                    detected_extension = "java"
                elif "function" in code_content or "const" in code_content:
                    detected_extension = "js"
            elif "def " in code_content or "import " in code_content and "from " in code_content:
                detected_extension = "py"
            elif "function" in code_content or "const" in code_content or "let" in code_content:
                if "React" in code_content or "jsx" in code_content.lower():
                    detected_extension = "jsx"
                else:
                    detected_extension = "js"
            elif "SELECT" in code_content.upper() or "CREATE TABLE" in code_content.upper():
                detected_extension = "sql"

            filename = f"codigo_{task_id[:8]}.{detected_extension}"
            media_type = "text/plain"

            return Response(
                content=code_content,
                media_type=media_type,
                headers={
                    "Content-Disposition": f"attachment; filename={filename}"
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
