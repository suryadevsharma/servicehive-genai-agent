from fastapi import APIRouter, HTTPException
from backend.app.schemas.models import ChatRequest, ChatResponse
from backend.app.agent.core import get_agent_executor

router = APIRouter()

# Initialize agent
agent = get_agent_executor()

@router.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):
    try:
        response = agent.invoke(
            {"input": request.query},
            config={"configurable": {"session_id": request.session_id}}
        )
        return ChatResponse(
            response=response["output"],
            session_id=request.session_id
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
