from src.models.session import Session as SessionModel
from fastapi import Depends
from src.database.database import get_db
from typing import Annotated
from sqlalchemy.orm import Session

class SessionRepository:
    def __init__(self, db: Annotated[Session, Depends(get_db)]):
        self.db = db

    def create_session(self, file_name: str, user_id: str):
        try:
            session = SessionModel(name=f"{file_name} {user_id}", user_id=user_id, created_by=user_id)
            self.db.add(session)
            self.db.flush()
            self.db.commit()
            return session.id
        except Exception as e:
            self.db.rollback()
            raise e

    def get_sessions(self, user_id: str):
        try:
            sessions = self.db.query(SessionModel).filter(SessionModel.user_id == user_id).all()
            return sessions
        except Exception as e:
            raise e
