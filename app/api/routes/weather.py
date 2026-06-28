from typing import Optional

from fastapi import APIRouter, Depends

from app.api.dependencies import get_current_user
from app.agents.tool_agent import ToolAgent


router = APIRouter(
    prefix="/weather",
    tags=["Weather"]
)

tool_agent = ToolAgent()


@router.get("")
async def get_weather(
    city: Optional[str] = None,
    current_user=Depends(get_current_user)
):
    result = await tool_agent.get_weather(
        city
    )

    return result