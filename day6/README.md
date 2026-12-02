# Day 6 – StudentConnect API

## Project Description
StudentConnect is a student management and chatbot API developed using FastAPI. It demonstrates data validation, API routing, asynchronous endpoints, dependency injection, chat history management, and CORS configuration.

## Technologies Used
- Python
- FastAPI
- Pydantic
- Uvicorn
- Python-dotenv

## Features
1. Chat API with session-based message history.
2. Get chat history using a session ID.
3. Delete chat history.
4. Add and view student details.
5. Validate student marks between 0 and 100.
6. Handle errors using HTTPException.
7. Use APIRouter to organize API endpoints.
8. Use Depends() for dependency injection.
9. Demonstrate asynchronous API endpoints.
10. Enable CORS using CORSMiddleware.
11. Load application settings from a `.env` file.

## Project Structure
```text
day6/
├── main.py
├── schemas.py
├── dependencies.py
├── config.py
├── bot.py
├── .env
├── .env.example
├── .gitignore
├── requirements.txt
└── routers/
    ├── __init__.py
    ├── chat.py
    └── students.py
```

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Welcome message |
| GET | `/health` | Check API status |
| GET | `/async-demo` | Async API demonstration |
| POST | `/chat` | Send a chatbot message |
| GET | `/history/{session_id}` | Get chat history |
| DELETE | `/history/{session_id}` | Delete chat history |
| POST | `/students` | Add a student |
| GET | `/students` | View all students |
| GET | `/students/{student_id}` | View a student by ID |

## How to Run

1. Open the project folder in VS Code.
2. Activate the existing virtual environment.
3. Install the required packages:

```bash
python -m pip install -r requirements.txt
```

4. Start the FastAPI server:

```bash
python -m uvicorn main:app --reload
```

5. Open Swagger UI:

```text
http://127.0.0.1:8000/docs
```

## Validation
- Student marks must be between 0 and 100.
- Student names must contain at least 2 characters.
- Invalid input returns a validation error.
- Missing students or chat sessions return 404 errors.
- Duplicate students return a 400 error.

## Learning Outcome
Learned how to build structured REST APIs using FastAPI, validate data using Pydantic, organize routes, manage chat sessions, handle exceptions, use dependency injection, configure CORS, and load environment settings.