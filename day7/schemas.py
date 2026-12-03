
from pydantic import BaseModel, Field


class StudentCreate(BaseModel):
    name: str = Field(min_length=2, max_length=50)
    department: str = Field(min_length=2, max_length=30)
    marks: float = Field(ge=0, le=100)


class StudentResponse(BaseModel):
    id: int
    name: str
    department: str
    marks: float


class ChatRequest(BaseModel):
    message: str = Field(min_length=1, max_length=500)


class ChatResponse(BaseModel):
    id: int
    message: str
    reply: str
