from fastapi import APIRouter, Depends
from pydantic import BaseModel
from typing import TYPE_CHECKING
from app.api.dependencies import get_llm_service

if TYPE_CHECKING:
    from app.services.llm_service import LLMService

router = APIRouter(prefix="/chat", tags=["chat"])

class ChatRequest(BaseModel):
    query: str

class ChatResponse(BaseModel):
    answer: str

@router.post("/", response_model=ChatResponse)
async def ask_lawyer(
    request: ChatRequest,
    llm_service: "LLMService" = Depends(get_llm_service)
):
    answer = await llm_service.get_legal_advice(request.query)
    return ChatResponse(answer=answer)
