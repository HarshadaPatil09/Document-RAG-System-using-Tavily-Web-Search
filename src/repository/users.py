from fastapi import Depends
from src.database.database import get_db
from src.models.users import User
from typing import Annotated
from sqlalchemy.orm import Session

class UserRepository:
    def __init__(self, db: Annotated[Session, Depends(get_db)]):
        self.db = db

    def get_user(self, email: str):
        return self.db.query(User).filter(User.email == email).first()

    def register_user(self, user_dict: dict):
        try:
            self.db.add(User(**user_dict))
            self.db.commit()
            return True
        except Exception as e:
            self.db.rollback()
            raise e
