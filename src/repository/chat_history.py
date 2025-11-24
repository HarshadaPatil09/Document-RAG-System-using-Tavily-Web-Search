from src.models.chat_history import ChatHistory
from fastapi import Depends
from src.database.database import get_db
from typing import Annotated
from sqlalchemy.orm import Session
from sqlalchemy import desc

class ChatHistoryRepository:
    def __init__(self, db: Annotated[Session, Depends(get_db)]):
        self.db = db

    def add_user_prompt(self, user_prompt: str, session_id: str):
        try:
            self.db.add(ChatHistory(role="user", message=user_prompt, session_id=session_id))
            self.db.commit()
            return True
        except Exception as e:
            self.db.rollback()
            raise e

    def add_llm_response(self, llm_response: str, session_id: str):
        try:
            self.db.add(ChatHistory(role="assistant", message=llm_response, session_id=session_id))
            self.db.commit()
            return True
        except Exception as e:
            self.db.rollback()
            raise e

    def add_web_response(self, web_response: str, session_id: str):
        try:
            self.db.add(ChatHistory(role="web_search", message=web_response, session_id=session_id))
            self.db.commit()
            return True
        except Exception as e:
            self.db.rollback()
            raise e

    def get_chat_history(self, session_id: str, limit: int = 10):
        try:
            history = (
                self.db.query(ChatHistory)
                .filter(ChatHistory.session_id == session_id)
                .order_by(desc(ChatHistory.created_at))
                .limit(limit)
                .all()
            )
            return [{"role": h.role, "message": h.message, "created_at": h.created_at} for h in history]
        except Exception as e:
            raise e
