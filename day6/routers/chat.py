from fastapi import APIRouter, Depends, HTTPException, status

from schemas import ChatRequest, ChatResponse
from dependencies import get_chat_sessions
from bot import get_reply
from config import BOT_NAME

router = APIRouter()


# POST: Send message and receive chatbot reply
@router.post(
    "/chat",
    response_model=ChatResponse,
    status_code=status.HTTP_200_OK
)
def chat(
    request: ChatRequest,
    sessions: dict = Depends(get_chat_sessions)
):

    session_id = request.session_id

    # Create a session if it does not exist
    if session_id not in sessions:
        sessions[session_id] = []

    # Generate chatbot reply
    reply = get_reply(request.message)

    # Save user message and bot reply
    sessions[session_id].append({
        "user": request.message,
        "bot": reply
    })

    return {
        "reply": reply,
        "history": sessions[session_id]
    }


# GET: View chat history
@router.get("/history/{session_id}")
def get_history(
    session_id: str,
    sessions: dict = Depends(get_chat_sessions)
):

    if session_id not in sessions:
        raise HTTPException(
            status_code=404,
            detail="Chat session not found"
        )

    return {
        "session_id": session_id,
        "history": sessions[session_id]
    }


# DELETE: Delete chat history
@router.delete("/history/{session_id}")
def delete_history(
    session_id: str,
    sessions: dict = Depends(get_chat_sessions)
):

    if session_id not in sessions:
        raise HTTPException(
            status_code=404,
            detail="Chat session not found"
        )

    del sessions[session_id]

    return {
        "message": "Chat history deleted successfully",
        "session_id": session_id
    }