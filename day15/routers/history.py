
from fastapi import APIRouter, HTTPException

from db import get_history, clear_history

router = APIRouter()


@router.get("/history/{session_id}")
def view_history(session_id: str):

    if not session_id.strip():
        raise HTTPException(
            status_code=400,
            detail="Session ID cannot be empty"
        )

    messages = get_history(session_id)

    return {
        "session_id": session_id,
        "total_messages": len(messages),
        "history": messages
    }


@router.delete("/history/{session_id}")
def delete_history(session_id: str):

    if not session_id.strip():
        raise HTTPException(
            status_code=400,
            detail="Session ID cannot be empty"
        )

    clear_history(session_id)

    return {
        "message": "Chat history deleted successfully",
        "session_id": session_id
    }
