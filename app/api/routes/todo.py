from fastapi import APIRouter, Depends

from app.api.dependencies import get_current_user
from app.agents.tool_agent import ToolAgent


router = APIRouter(
    prefix="/todo",
    tags=["Todo"]
)

tool_agent = ToolAgent()


@router.get("/list")
async def list_tasks(
    current_user=Depends(get_current_user)
):
    result = await tool_agent.list_tasks(
        current_user["username"]
    )

    return result


@router.post("/add")
async def add_task(
    task: str,
    current_user=Depends(get_current_user)
):
    result = await tool_agent.add_task(
        current_user["username"],
        task
    )

    return result


@router.post("/update/{task_id}")
async def update_task(
    task_id: int,
    task: str,
    current_user=Depends(get_current_user)
):
    result = await tool_agent.update_task(
        current_user["username"],
        task_id,
        task
    )

    return result


@router.post("/complete/{task_id}")
async def complete_task(
    task_id: int,
    current_user=Depends(get_current_user)
):
    result = await tool_agent.complete_task(
        current_user["username"],
        task_id
    )

    return result


@router.delete("/delete/{task_id}")
async def delete_task(
    task_id: int,
    current_user=Depends(get_current_user)
):
    result = await tool_agent.delete_task(
        current_user["username"],
        task_id
    )

    return result