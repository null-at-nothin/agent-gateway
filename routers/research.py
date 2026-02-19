import asyncio

from fastapi import APIRouter
from pydantic import BaseModel

from agents.research import ResearchAgent
from database import create_task
from runner import run_agent

router = APIRouter(prefix="/tasks", tags=["research"])


class TaskRequest(BaseModel):
    task: str
    context: str | None = None


@router.post("/research")
async def create_research_task(body: TaskRequest):
    task_id = create_task("research", body.task, body.context)
    asyncio.create_task(run_agent(task_id, ResearchAgent(), body.task, body.context))
    return {"task_id": task_id}
