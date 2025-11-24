from pydantic import BaseModel, EmailStr

class LoginSchema(BaseModel):
    email: EmailStr 
    password: str 

class Token(BaseModel):
    token: str