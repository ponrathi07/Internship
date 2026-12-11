
from pathlib import Path

from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel

from rag_pipeline import RAGPipeline
from ml_classifier import QuestionClassifier


BASE_DIR = Path(__file__).resolve().parent
DOCUMENT_FOLDER = BASE_DIR / "documents"
STATIC_FOLDER = BASE_DIR / "static"

SUPPORTED_FORMATS = [".txt", ".pdf", ".md"]

app = FastAPI(
    title="KnowBot API",
    description="AI-powered Document Question Answering System",
    version="1.0"
)

app.mount(
    "/static",
    StaticFiles(directory=str(STATIC_FOLDER)),
    name="static"
)

rag_pipeline = None
classifier = None


class QuestionRequest(BaseModel):
    question: str


def reload_rag_pipeline():
    global rag_pipeline

    rag_pipeline = RAGPipeline()


@app.on_event("startup")
def startup_event():

    global classifier

    DOCUMENT_FOLDER.mkdir(exist_ok=True)

    print("Starting KnowBot...")

    reload_rag_pipeline()

    classifier = QuestionClassifier()

    print("KnowBot is ready!")


@app.get("/")
def home():
    return FileResponse(STATIC_FOLDER / "index.html")


@app.get("/health")
def health_check():

    return {
        "status": "healthy",
        "application": "KnowBot",
        "message": "API is running successfully"
    }


@app.post("/ask")
def ask_question(request: QuestionRequest):

    if rag_pipeline is None or classifier is None:
        raise HTTPException(
            status_code=503,
            detail="KnowBot is still initializing"
        )

    question = request.question.strip()

    if not question:
        raise HTTPException(
            status_code=400,
            detail="Question cannot be empty"
        )

    category = classifier.predict_category(question)

    result = rag_pipeline.ask_question(question)

    return {
        "question": question,
        "category": category,
        "answer": result["answer"],
        "sources": result["sources"]
    }


@app.get("/documents")
def get_documents():

    DOCUMENT_FOLDER.mkdir(exist_ok=True)

    filenames = [
        file.name
        for file in DOCUMENT_FOLDER.iterdir()
        if file.is_file()
        and file.suffix.lower() in SUPPORTED_FORMATS
    ]

    return {
        "total_documents": len(filenames),
        "documents": sorted(filenames)
    }


@app.post("/upload")
async def upload_document(file: UploadFile = File(...)):

    filename = Path(file.filename or "").name

    if not filename:
        raise HTTPException(
            status_code=400,
            detail="Invalid filename"
        )

    extension = Path(filename).suffix.lower()

    if extension not in SUPPORTED_FORMATS:
        raise HTTPException(
            status_code=400,
            detail="Only TXT, PDF and Markdown files are supported"
        )

    content = await file.read()

    if not content:
        raise HTTPException(
            status_code=400,
            detail="Uploaded file is empty"
        )

    if len(content) > 10 * 1024 * 1024:
        raise HTTPException(
            status_code=413,
            detail="File size must not exceed 10 MB"
        )

    DOCUMENT_FOLDER.mkdir(exist_ok=True)

    file_path = DOCUMENT_FOLDER / filename

    if file_path.exists():
        raise HTTPException(
            status_code=409,
            detail="A document with this filename already exists"
        )

    try:
        file_path.write_bytes(content)

        reload_rag_pipeline()

        return {
            "message": "Document uploaded successfully",
            "filename": filename
        }

    except Exception as error:

        file_path.unlink(missing_ok=True)

        raise HTTPException(
            status_code=500,
            detail=f"Document processing failed: {str(error)}"
        )


@app.delete("/documents/{filename}")
def delete_document(filename: str):

    safe_filename = Path(filename).name

    if safe_filename != filename:
        raise HTTPException(
            status_code=400,
            detail="Invalid filename"
        )

    file_path = DOCUMENT_FOLDER / safe_filename

    if not file_path.exists() or not file_path.is_file():
        raise HTTPException(
            status_code=404,
            detail="Document not found"
        )

    if file_path.suffix.lower() not in SUPPORTED_FORMATS:
        raise HTTPException(
            status_code=400,
            detail="Unsupported document format"
        )

    try:
        file_path.unlink()

        reload_rag_pipeline()

        return {
            "message": "Document deleted successfully",
            "filename": safe_filename
        }

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=f"Document deletion failed: {str(error)}"
        )
