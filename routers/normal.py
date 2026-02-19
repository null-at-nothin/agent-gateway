import asyncio

from fastapi import APIRouter
from pydantic import BaseModel

from agents.normal import NormalAgent
from database import create_task
from runner import run_agent

router = APIRouter(prefix="/tasks", tags=["normal"])


class TaskRequest(BaseModel):
    task: str
    context: str | None = None


@router.post("/normal")
async def create_normal_task(body: TaskRequest):
    task_id = create_task("normal", body.task, body.context)
    asyncio.create_task(run_agent(task_id, NormalAgent(), body.task, body.context))
    return {"task_id": task_id}
