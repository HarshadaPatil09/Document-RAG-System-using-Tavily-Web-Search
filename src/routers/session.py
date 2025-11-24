from fastapi.routing import APIRouter
from src.schemas.response import Response
from fastapi import  Depends
from src.utils.response import generate_response
from src.services.auth import AuthService
from typing import Annotated
from src.services.session import SessionService
from src.services.embedding import EmbeddingService
from src.services.chat_history import ChatHistoryService

session_router = APIRouter(tags=["chat"])

@session_router.post("/", response_model=Response)
async def session(
    chat_id: str,
    query: str,
    session_service: Annotated[SessionService, Depends(SessionService)],
    chat_history_service: Annotated[ChatHistoryService, Depends(ChatHistoryService)],
    embedding_service: Annotated[EmbeddingService, Depends(EmbeddingService)],
    payload: dict = Depends(AuthService.authorize_user()),
):
    try:
        result = session_service.chat(
            query, chat_id, chat_history_service, embedding_service
        )
        return generate_response(status_code=200, data=result)

    except Exception as e:
        return generate_response(status_code=500, error=str(e))


@session_router.get("/", response_model=Response)
async def get_chat(
    session_service: Annotated[SessionService, Depends(SessionService)],
    payload: dict = Depends(AuthService.authorize_user()),
):
    try:
        user_id = str(payload["sub"])
        chats = session_service.get_chats(user_id)
        return generate_response(status_code=200, data=chats)

    except Exception as e:
        return generate_response(status_code=500, error=str(e))
