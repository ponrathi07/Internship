
from fastapi import APIRouter, HTTPException

from schemas.chat import ChatRequest, ChatResponse
from services.retriever import DocumentRetriever
from services.llm import generate_answer
from db import save_message

router = APIRouter()

# Initialize document retrieval
retriever = DocumentRetriever()

SIMILARITY_THRESHOLD = 0.45


@router.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest):

    session_id = request.session_id.strip()
    question = request.question.strip()

    if not session_id:
        raise HTTPException(
            status_code=400,
            detail="Session ID cannot be empty"
        )

    if not question:
        raise HTTPException(
            status_code=400,
            detail="Question cannot be empty"
        )

    try:
        # Retrieve relevant document chunks
        results = retriever.retrieve(question, top_k=3)

        relevant_results = [
            result for result in results
            if result["similarity"] >= SIMILARITY_THRESHOLD
        ]

        # Generate answer using retrieved documents
        if relevant_results:
            answer = generate_answer(question, relevant_results)
            sources = list(dict.fromkeys(
                result["filename"] for result in relevant_results
            ))
        else:
            answer = "Information not found in the uploaded documents."
            sources = []

        # Save conversation in SQLite
        save_message(session_id, "user", question)
        save_message(session_id, "assistant", answer)

        return ChatResponse(
            session_id=session_id,
            question=question,
            answer=answer,
            sources=sources
        )

    except Exception as error:
        raise HTTPException(
            status_code=503,
            detail=f"Chat service is temporarily unavailable: {str(error)}"
        )
