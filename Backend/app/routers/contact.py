from fastapi import APIRouter
from fastapi_mail import MessageSchema
from app.core.email import fast_mail
from app.schemas.contact import ContactRequest

router = APIRouter(
    prefix="/contact",
    tags=["Contact"]
)

@router.post("/")
async def send_contact(data: ContactRequest):
    message = MessageSchema(
        subject=" Contact Us Message ",
        recipients=["m98669762@gmail.com"],
        body=f"""
Name: {data.name}
Contact No: {data.contact}
Email: {data.email}

Message:
{data.message}
""",
        subtype="plain"
    )

    await fast_mail.send_message(message)
    return {"message": "Message sent successfully"}
