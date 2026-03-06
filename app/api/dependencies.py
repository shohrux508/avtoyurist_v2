import typing
from fastapi import Request

if typing.TYPE_CHECKING:
    from app.services.llm_service import LLMService

def get_llm_service(request: Request) -> "LLMService":
    return request.app.state.container.get("llm_service")
