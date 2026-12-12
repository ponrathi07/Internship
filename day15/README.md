# StudentAI – Smart Student Assistant

## Project Overview

StudentAI is an AI-powered student assistant that combines Retrieval-Augmented Generation (RAG) and Machine Learning to support students with academic information and performance prediction.

Students can ask questions about uploaded academic documents, predict mathematics scores, and view their previous conversations.

## Features

- **AI Document Chat:** Answers academic questions using uploaded documents.
- **Source Identification:** Displays the documents used to generate answers.
- **ML Score Prediction:** Predicts mathematics scores using reading and writing scores.
- **Chat History:** Stores conversations using SQLite.
- **Web Interface:** Simple and responsive interface.
- **REST API:** FastAPI endpoints with automatic Swagger documentation.

## Technologies Used

- Python
- FastAPI
- Google Gemini API
- Retrieval-Augmented Generation (RAG)
- Machine Learning
- Scikit-learn
- Pandas
- SQLite
- HTML, CSS and JavaScript
- Pytest

## Project Structure

```text
day15/
├── routers/
├── schemas/
├── services/
├── documents/
├── models/
├── static/
├── tests/
├── main.py
├── db.py
├── requirements.txt
├── Dockerfile
├── .dockerignore
├── .env.example
└── README.md
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/ponrathi07/Internship.git
cd Internship/day15
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

Activate it on Windows:

```powershell
..\venv\Scripts\Activate.ps1
```

Alternatively, use your existing shared virtual environment.

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure the Gemini API Key

Create a `.env` file in the project folder.

```text
GEMINI_API_KEY=your_gemini_api_key
```

Do not upload your `.env` file to GitHub.

### 5. Prepare the ML Model

Make sure `models/model.joblib` is available.

If necessary, copy it from the Day 11 project:

```powershell
Copy-Item ..\day11\model.joblib .\models\model.joblib
```

### 6. Run the Application

```bash
python -m uvicorn main:app --reload
```

Open the application:

```text
http://127.0.0.1:8000
```

API documentation:

```text
http://127.0.0.1:8000/docs
```

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/health` | Check application status |
| POST | `/chat` | Ask academic questions |
| POST | `/predict` | Predict mathematics score |
| GET | `/history/{session_id}` | Retrieve chat history |
| DELETE | `/history/{session_id}` | Delete chat history |

## Machine Learning Prediction

The model uses:

- Reading Score
- Writing Score

It predicts the student's mathematics score.

Example request:

```json
{
  "reading_score": 80,
  "writing_score": 75
}
```

## Automated Testing

Run all tests using:

```bash
python -m pytest tests/ -v
```

## Architecture

```text
             Student
                |
                v
         Web Interface
          HTML / CSS / JS
                |
                v
          FastAPI Backend
                |
       +--------+--------+
       |        |        |
       v        v        v
      RAG       ML     SQLite
    Service   Model   Database
       |        |
       v        v
    Gemini   Prediction
      API     Result
       |
       v
   Answer with
     Sources
```

## Future Enhancements

- Student login and authentication.
- More academic prediction models.
- Support for additional document formats.
- Cloud deployment.
- Improved student performance analytics.

## Author

**Ponrathi S**

Artificial Intelligence and Machine Learning

## Project

StudentAI – Smart Student Assistant

Developed as part of the AI/ML Internship – Day 15 Final Project.