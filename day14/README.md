# KnowBot – AI-Powered Document Question Answering System

## Project Overview

KnowBot is an AI-powered document question-answering system that allows users to upload documents and ask questions about their content.

It uses Retrieval-Augmented Generation (RAG) to retrieve relevant information from documents and generate answers using Google's Gemini API.

## Features

- Upload TXT, PDF and Markdown documents.
- Extract text from uploaded documents.
- Split documents into smaller chunks.
- Generate embeddings using Gemini.
- Retrieve relevant content using cosine similarity.
- Generate answers using Gemini.
- Display source document filenames.
- Return a not-found message when information is unavailable.
- Classify questions using Machine Learning.
- Upload and delete documents through the web interface.

## Technologies Used

- Python
- FastAPI
- Google Gemini API
- NumPy
- Scikit-learn
- TF-IDF
- Multinomial Naive Bayes
- HTML
- CSS
- JavaScript
- PyPDF

## RAG Workflow

1. Upload documents.
2. Extract document text.
3. Split text into chunks.
4. Generate document embeddings.
5. Store embeddings in an in-memory vector store.
6. Convert the user's question into an embedding.
7. Retrieve relevant document chunks using cosine similarity.
8. Send the retrieved context to Gemini.
9. Display the answer with source filenames.

## Project Setup

Install dependencies:

```bash
pip install -r requirements.txt
```

Create a `.env` file and add your Gemini API key:

```env
GEMINI_API_KEY=your_api_key
```

Run the application:

```bash
python -m uvicorn main:app --reload
```

Open the website:

```text
http://127.0.0.1:8000/
```

API documentation:

```text
http://127.0.0.1:8000/docs
```

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | / | Open website |
| GET | /health | Check API status |
| POST | /upload | Upload documents |
| POST | /ask | Ask questions |
| GET | /documents | List documents |
| DELETE | /documents/{filename} | Delete documents |

## Learning Outcomes

- Understanding Retrieval-Augmented Generation.
- Working with text extraction and document chunking.
- Generating embeddings.
- Understanding cosine similarity.
- Building a simple vector store.
- Connecting an LLM with a FastAPI application.
- Applying Machine Learning for question classification.
- Building a complete document Q&A application.