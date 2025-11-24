from fastapi.security import HTTPBearer
from datetime import datetime, timedelta
import jwt
from src.config.settings import settings
from src.models.users import User
from fastapi import HTTPException, status
from src.utils.pass_hashing import Hasher
from src.utils.response import HttpConstants
from fastapi import Depends


class CheckBearer(HTTPBearer):
    pass


class AuthService:

    @staticmethod
    def generate_payload():
        now = datetime.utcnow()
        exp_time = now + timedelta(hours=24)

        payload = {
            "sub": None,              
            "exp": exp_time,
            "iat": now,
            "nbf": now,
        }

        return payload

    @staticmethod
    def generate_token(user_cred: User):
        payload = AuthService.generate_payload()
        payload["sub"] = str(user_cred.id)

        token = jwt.encode(
            payload,
            settings.SECRET_KEY,
            algorithm=settings.ALGORITHM
        )

        return {"token": token}

    def check_user_exists(self, mail: str, password: str, user_service):

        db_user = user_service.get_user(mail)
        if not db_user:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=HttpConstants.HTTP_404_USER,
            )

        if not Hasher.verify_password(password, db_user.password):
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail=HttpConstants.HTTP_401_RESPONSE,
            )

        return AuthService.generate_token(db_user)

    @staticmethod
    def validate_token(token: str = Depends(CheckBearer())):

        try:
            token_payload = jwt.decode(
                token.credentials,
                settings.SECRET_KEY,
                algorithms=[settings.ALGORITHM],
                options={"verify_aud": False}   
            )
            return token_payload

        except jwt.ExpiredSignatureError:
            raise HTTPException(
                status_code=401,
                detail="Token expired"
            )

        except jwt.InvalidTokenError:
            raise HTTPException(
                status_code=401,
                detail="Invalid token"
            )

    @staticmethod
    def authorize_user():
        def access_id(payload: dict = Depends(AuthService.validate_token)):
            return payload
        return access_id
