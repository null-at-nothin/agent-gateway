from fastapi import FastAPI, HTTPException

from database import get_task, init_db
from routers import coding, normal, research

app = FastAPI(title="agent-gateway")

app.include_router(normal.router)
app.include_router(coding.router)
app.include_router(research.router)


@app.on_event("startup")
def startup():
    init_db()


@app.get("/tasks/{task_id}")
def get_task_status(task_id: str):
    task = get_task(task_id)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    return {
        "task_id": task["id"],
        "agent_type": task["agent_type"],
        "status": task["status"],
        "result": task["result"],
        "error": task["error"],
        "created_at": task["created_at"],
        "updated_at": task["updated_at"],
    }
