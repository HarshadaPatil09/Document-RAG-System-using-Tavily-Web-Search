from typing import Annotated
from fastapi import Depends, UploadFile
from src.repository.document import DocumentRepository
from src.utils.summary_generation import SummaryUtil
from src.utils.file_handler import save_file, TextExtraction
from src.services.embedding import EmbeddingService
from src.services.session import SessionService

class DocumentService:
    def __init__(self, document_repo: Annotated[DocumentRepository, Depends(DocumentRepository)]):
        self.document_repo = document_repo

    def register_document(self, document: UploadFile, document_dict: dict, embedding_service: EmbeddingService, session_service: SessionService):
        file_path = save_file(document)
        text = TextExtraction.extract_text_by_file(file_path)
        summary = SummaryUtil.generate_summary(text)
        document_dict["name"] = str(document.filename)
        document_dict["summary"] = summary
        document_id = self.document_repo.register_document(document_dict)
        embedding_service.update_embeddings(context=text, document_id=document_id, user_id=document_dict.get("created_by"))
        session_id = session_service.create_session(str(document.filename), document_dict.get("created_by"))
        return session_id
