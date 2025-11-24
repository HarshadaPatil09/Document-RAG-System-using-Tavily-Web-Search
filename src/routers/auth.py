from fastapi.routing import APIRouter
from src.schemas.response import Response
from src.schemas.auth import  LoginSchema
from src.services.auth import AuthService
from src.services.users import UserService
from typing import Annotated
from fastapi import Depends, HTTPException, status
from src.utils.response import HttpConstants, generate_response

auth_router = APIRouter(tags='Auth')

@auth_router.post("/login", response_model=Response)
async def login(
    login_cred: LoginSchema,
    auth_service: Annotated[AuthService, Depends(AuthService)],
    user_service: Annotated[UserService, Depends(UserService)],
):
    try:
        token = auth_service.check_user_exists(
            login_cred.email, login_cred.password, user_service
        )
        if token:
            return generate_response(status_code=status.HTTP_200_OK, data=token)

        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=HttpConstants.HTTP_500_RESPONSE,
        )
    except HTTPException as e:
        return generate_response(status_code=e.status_code, error=e.detail)
    except Exception as e:
        return generate_response(status_code=500, error=str(e))
