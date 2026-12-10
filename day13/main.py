
import logging
import uuid

from contextlib import asynccontextmanager
from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pathlib import Path
from fastapi.responses import StreamingResponse
from pydantic import BaseModel, Field

import database
from gemini_service import generate_reply, stream_reply, client
from fallback import get_fallback_reply


logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


# Initialize database when application starts
@asynccontextmanager
async def lifespan(app: FastAPI):
    database.init_db()
    print("SmartChat database initialized!")
    yield



app = FastAPI(
    title="SmartChat - AI Chatbot",
    description="AI chatbot using Gemini API and SQLite",
    version="1.0.0",
    lifespan=lifespan
)

# Connect the static folder
BASE_DIR = Path(__file__).resolve().parent

app.mount(
    "/static",
    StaticFiles(directory=BASE_DIR / "static"),
    name="static"
)



# Request format
class ChatRequest(BaseModel):
    message: str = Field(min_length=1, max_length=2000)
    session_id: str | None = None


# Home endpoint
@app.get("/")
def home():
    return FileResponse(BASE_DIR / "static" / "index.html")
@app.get("/health")
def health_check():
    return {
        "status": "online",
        "application": "SmartChat"
    }

# Normal chat endpoint
@app.post("/chat")
def chat(request: ChatRequest):

    message = request.message.strip()

    if not message:
        raise HTTPException(
            status_code=422,
            detail="Message cannot be empty"
        )

    session_id = request.session_id or str(uuid.uuid4())

    # Retrieve previous conversation
    history = database.get_recent_history(session_id)

    # Add current user message
    history.append({
        "role": "user",
        "content": message
    })

    # Generate AI response or fallback
    mode = "gemini"

    if client is None:
        reply = get_fallback_reply(message)
        mode = "fallback"

    else:
        try:
            reply = generate_reply(history)

            if not reply or not reply.strip():
                reply = get_fallback_reply(message)
                mode = "fallback"

        except Exception as error:
            logger.error(
                "Gemini request failed: %s",
                type(error).__name__
            )

            reply = get_fallback_reply(message)
            mode = "fallback"

    # Save both messages
    try:
        database.save_message(
            session_id,
            "user",
            message
        )

        database.save_message(
            session_id,
            "assistant",
            reply
        )

    except Exception:
        logger.exception("Unable to save chat history")
        raise HTTPException(
            status_code=500,
            detail="Unable to save chat history"
        )

    return {
        "session_id": session_id,
        "message": message,
        "reply": reply,
        "mode": mode
    }


# Get conversation history
@app.get("/history/{session_id}")
def get_history(session_id: str):

    try:
        history = database.get_recent_history(session_id)

        return {
            "session_id": session_id,
            "history": history
        }

    except Exception:
        logger.exception("Unable to retrieve chat history")
        raise HTTPException(
            status_code=500,
            detail="Unable to retrieve chat history"
        )

# Streaming chat endpoint
@app.post("/chat/stream")
def chat_stream(request: ChatRequest):

    message = request.message.strip()

    if not message:
        raise HTTPException(
            status_code=422,
            detail="Message cannot be empty"
        )

    session_id = request.session_id or str(uuid.uuid4())

    # Get previous conversation
    history = database.get_recent_history(session_id)

    history.append({
        "role": "user",
        "content": message
    })

    # Save user message
    database.save_message(
        session_id,
        "user",
        message
    )

    def generate():

        full_reply = ""

        # Use fallback if API key is missing
        if client is None:
            full_reply = get_fallback_reply(message)
            yield full_reply

        else:
            try:
                for chunk in stream_reply(history):
                    if chunk:
                        full_reply += chunk
                        yield chunk

                # Handle empty Gemini response
                if not full_reply.strip():
                    full_reply = get_fallback_reply(message)
                    yield full_reply

            except Exception as error:
                logger.error(
                    "Gemini streaming failed: %s",
                    type(error).__name__
                )

                if not full_reply:
                    full_reply = get_fallback_reply(message)
                    yield full_reply

        # Save the final assistant response
        if full_reply.strip():
            database.save_message(
                session_id,
                "assistant",
                full_reply
            )

    return StreamingResponse(
        generate(),
        media_type="text/plain",
        headers={
            "X-Session-ID": session_id,
            "Cache-Control": "no-cache"
        }
    )
