
from fastapi import APIRouter, Depends, HTTPException
import sqlite3

from database import get_db
from schemas import ChatRequest, ChatResponse
import crud

router = APIRouter()


def get_reply(message):
    message = message.lower().strip()

    if "hello" in message or "hi" in message:
        return "Hello! How can I help you?"
    elif "python" in message:
        return "Python is a popular programming language."
    elif "bye" in message:
        return "Goodbye! Have a nice day."
    else:
        return "Sorry, I don't understand your message."


@router.post("/chat", response_model=ChatResponse)
def chat(
    request: ChatRequest,
    connection: sqlite3.Connection = Depends(get_db)
):
    try:
        reply = get_reply(request.message)

        return crud.save_message(
            connection,
            request.message,
            reply
        )
    except sqlite3.Error:
        raise HTTPException(
            status_code=500,
            detail="Unable to save chat message"
        )


@router.get("/messages", response_model=list[ChatResponse])
def get_messages(connection: sqlite3.Connection = Depends(get_db)):
    return crud.get_all_messages(connection)
