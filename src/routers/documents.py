from fastapi.routing import APIRouter
from fastapi import File, UploadFile, Depends, HTTPException
from src.services.auth import AuthService
from src.services.documents import DocumentService
from src.services.embedding import EmbeddingService
from src.services.session import SessionService
from src.schemas.response import Response
from src.utils.response import  generate_response
from typing import Annotated

document_router = APIRouter(tags=["document"])

@document_router.post("/", response_model=Response)
async def upload_document(
    document_service: Annotated[DocumentService, Depends(DocumentService)],
    embedding_service: Annotated[EmbeddingService, Depends(EmbeddingService)],
    session_service: Annotated[SessionService, Depends(SessionService)],
    document: UploadFile = File(...),
    payload: dict = Depends(AuthService.authorize_user()),
):
    try:
        document_dict = {
            "created_by": str(payload["sub"]),
            "user_id": str(payload["sub"]),
        }

        data = document_service.register_document(
            document, document_dict, embedding_service, session_service
        )
        return generate_response(status_code=200, data=data)

    except HTTPException as e:
        return generate_response(status_code=e.status_code, error=e.detail)
    except Exception as e:
        return generate_response(status_code=500, error=str(e))
