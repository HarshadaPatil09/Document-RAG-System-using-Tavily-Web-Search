from fastapi.routing import APIRouter
from src.schemas.response import Response
from src.schemas.users import UserRegister
from fastapi import  Depends
from src.utils.response import generate_response
from src.services.users import UserService
from typing import Annotated

user_router = APIRouter(tags=["user"])

@user_router.post("/", response_model=Response)
async def register_user(
    user: UserRegister,
    user_service: Annotated[UserService, Depends(UserService)],
):
    try:
        user_dict = user.model_dump()
        msg = user_service.register_user(user_dict)
        return generate_response(status_code=200, data=msg)

    except Exception as e:
        return generate_response(status_code=500, error=str(e))
