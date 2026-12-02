from pydantic import BaseModel, Field


# Chat request from the user
class ChatRequest(BaseModel):
    session_id: str = Field(min_length=1, max_length=50)
    message: str = Field(min_length=1, max_length=500)


# One conversation entry
class ChatMessage(BaseModel):
    user: str
    bot: str


# Chat API response
class ChatResponse(BaseModel):
    reply: str
    history: list[ChatMessage]


# Student input validation
class StudentIn(BaseModel):
    name: str = Field(min_length=2, max_length=50)
    department: str = Field(min_length=2, max_length=30)
    marks: float = Field(ge=0, le=100)


# Student response
class StudentOut(BaseModel):
    student_id: int
    name: str
    department: str
    marks: float