
from fastapi import APIRouter
from schemas import ChatRequest
from bot import get_reply

router = APIRouter()

@router.post("/chat")
def chat(request: ChatRequest):

    reply = get_reply(request.message)

    return {
        "message": request.message,
        "reply": reply
    }
