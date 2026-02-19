import asyncio

from database import update_task


async def run_agent(task_id: str, agent, task: str, context: str | None):
    loop = asyncio.get_running_loop()
    update_task(task_id, status="running")
    try:
        result = await loop.run_in_executor(None, agent.run, task, context)
        update_task(task_id, status="done", result=result)
    except Exception as e:
        update_task(task_id, status="failed", error=str(e))
