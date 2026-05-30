from pydantic import BaseModel, EmailStr

class ContactRequest(BaseModel):
    name: str
    contact: str
    email: EmailStr
    message: str
    