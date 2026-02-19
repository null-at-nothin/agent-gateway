import asyncio

from fastapi import APIRouter
from pydantic import BaseModel

from agents.coding import CodingAgent
from database import create_task
from runner import run_agent

router = APIRouter(prefix="/tasks", tags=["coding"])


class TaskRequest(BaseModel):
    task: str
    context: str | None = None


@router.post("/coding")
async def create_coding_task(body: TaskRequest):
    task_id = create_task("coding", body.task, body.context)
    asyncio.create_task(run_agent(task_id, CodingAgent(), body.task, body.context))
    return {"task_id": task_id}
