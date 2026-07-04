from fastapi import APIRouter

from src.schemas.chat import ChatRequest, ChatResponse
from src.services.chat_service import ChatService

router = APIRouter()

chat_service = ChatService()


@router.post(
    "",
    response_model=ChatResponse
)
async def chat(
    request: ChatRequest,
):

    result = chat_service.ask(
        session_id=request.session_id,
        question=request.question,
    )

    return ChatResponse(
        answer=result["answer"],
        sources=result["sources"],
    )