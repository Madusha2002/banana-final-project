from pydantic import BaseModel, EmailStr, constr

class Register(BaseModel):
    username: str
    email: EmailStr
    password:str

class Login(BaseModel):
    email: str
    password:str
