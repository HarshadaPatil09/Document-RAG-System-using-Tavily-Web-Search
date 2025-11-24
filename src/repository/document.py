from fastapi import Depends
from src.database.database import get_db
from src.models.documents import Document
from typing import Annotated
from sqlalchemy.orm import Session

class DocumentRepository:
    def __init__(self, db: Annotated[Session, Depends(get_db)]):
        self.db = db

    def register_document(self, document_dict: dict):
        try:
            document = Document(**document_dict)
            self.db.add(document)
            self.db.flush()
            self.db.commit()
            return str(document.id)
        except Exception as e:
            self.db.rollback()
            raise e
