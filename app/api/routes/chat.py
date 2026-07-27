from fastapi import APIRouter, Depends

from app.agents.parent_agent import ParentAgent
from app.api.dependencies import get_current_user
from app.models.request_models import ChatRequest


router = APIRouter(
    prefix="/chat",
    tags=["Chat"]
)

parent_agent = ParentAgent()


@router.post("")
async def chat(
    request: ChatRequest,
    current_user=Depends(get_current_user)
):
    result = await parent_agent.handle_query(
        query=request.query,
        username=current_user["username"]
    )

    return {
        "success": True,
        "intent": result["intent"],
        "data": result["response"]
    }