
from pydantic import BaseModel, Field
from typing import List


class ChatRequest(BaseModel):
    session_id: str = Field(min_length=1, max_length=100)
    question: str = Field(min_length=1, max_length=2000)


class ChatResponse(BaseModel):
    session_id: str
    question: str
    answer: str
    sources: List[str]


class HistoryMessage(BaseModel):
    id: int
    session_id: str
    role: str
    message: str
    created_at: str
