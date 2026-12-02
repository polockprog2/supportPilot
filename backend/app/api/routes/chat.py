from fastapi import APIRouter
from app.schemas.chat import chatMessage

router = APIRouter()

@router.get("/chat")
def recieved_message(chat: chatMessage):
    return {
        "success": True,
        "received_message": chat.message,
        "message_length": len(chat.message)
    }