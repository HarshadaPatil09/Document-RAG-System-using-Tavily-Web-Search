from typing import Annotated
from fastapi import Depends, HTTPException, status
from src.repository.users import UserRepository
from src.utils.response import HttpConstants , ResponseMessages
from src.utils.pass_hashing import Hasher

class UserService:
    def __init__(self, user_repo: Annotated[UserRepository, Depends(UserRepository)]):
        self.user_repo = user_repo

    def register_user(self, user_dict: dict):
        user = self.user_repo.get_user(user_dict.get("email"))
        if user:
            raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail=HttpConstants.HTTP_409_USER)
        user_dict["password"] = Hasher.hash_password(user_dict["password"])
        if self.user_repo.register_user(user_dict):
            return ResponseMessages.USER_ADDED_SUCCESS_MESSAGE

    def get_user(self, email: str):
        user = self.user_repo.get_user(email)
        if not user:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=HttpConstants.HTTP_404_USER)
        return user
