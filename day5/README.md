# Day 5 – StudentConnect: Student Management and Chat API

## Project Overview

StudentConnect is a Python-based REST API project developed using FastAPI. It provides student information from a CSV dataset and allows users to interact with a simple rule-based chatbot.

The project demonstrates how APIs can be created using FastAPI, how student records can be retrieved and filtered, and how chatbot functionality can be connected to an API.

## Objectives

- Understand REST APIs and HTTP methods.
- Create API endpoints using FastAPI.
- Read student information from a CSV dataset.
- Retrieve students using their ID.
- Filter students by department.
- Connect a rule-based chatbot to a POST API.
- Test API endpoints using Swagger UI.

## Technologies Used

- Python
- FastAPI
- Uvicorn
- Pandas
- Pydantic
- CSV

## Project Structure

```text
day5/
│
├── main.py
├── prepare_data.py
├── schemas.py
├── bot.py
├── clean.csv
├── requirements.txt
├── README.md
│
└── routers/
    ├── __init__.py
    ├── students.py
    └── chat.py
```

## Features

### 1. Hello World API
Displays a welcome message when the root endpoint is accessed.

### 2. Health Check API
Checks whether the FastAPI application is running.

### 3. Student Details API
Retrieves student information using a unique student ID.

### 4. Department Filtering API
Displays student records based on the requested department.

### 5. Chatbot API
Accepts a JSON message and returns a response from a rule-based chatbot.

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Hello World |
| GET | `/health` | Check API status |
| GET | `/students/{id}` | Get student by ID |
| GET | `/students?dept=CSE` | Filter students by department |
| POST | `/chat` | Get chatbot reply |

## Installation

Install the required libraries:

```bash
python -m pip install -r requirements.txt
```

## How to Run

1. Open the Day 5 project folder in VS Code.
2. Prepare the student dataset:

```bash
python prepare_data.py
```

3. Start the FastAPI server:

```bash
python -m uvicorn main:app --reload
```

4. Open the API documentation:

```text
http://127.0.0.1:8000/docs
```

## Chat API Example

### Request

```json
{
    "message": "Hello"
}
```

### Response

```json
{
    "message": "Hello",
    "reply": "Hello! How can I help you?"
}
```

## API Testing

All API endpoints are tested using FastAPI Swagger UI (`/docs`). The application can also be tested using curl or Postman.

## Learning Outcomes

- Learned how REST APIs work.
- Created GET and POST endpoints.
- Understood path and query parameters.
- Used JSON request bodies.
- Worked with CSV data using Pandas.
- Connected a rule-based chatbot to FastAPI.
- Tested API endpoints using Swagger UI.

## Conclusion

StudentConnect provided practical experience in building REST APIs using FastAPI. Through this project, I learned how to create routes, retrieve and filter student records, process JSON requests, and integrate chatbot functionality into a web API.