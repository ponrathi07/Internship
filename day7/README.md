# Day 7 – StudentConnect Database API

## Project Description
StudentConnect is a Student Management and Chat API developed using FastAPI and SQLite. It performs student CRUD operations, stores chatbot messages in a database, validates user input and tests API endpoints using pytest.

## Technologies Used
- Python
- FastAPI
- SQLite
- SQLAlchemy
- Pydantic
- Pytest
- Uvicorn

## Features
1. Add new student records.
2. View all student records.
3. Retrieve student details using ID.
4. Update student information.
5. Delete student records.
6. Store chatbot messages and replies in SQLite.
7. Validate student marks between 0 and 100.
8. Use parameterised SQL queries to prevent SQL injection.
9. Manage database connections using Depends().
10. Handle errors using HTTPException.
11. Record application events using logging.
12. Test API endpoints using pytest and TestClient.

## Database Tables

### Students Table
- id
- name
- department
- marks

### Messages Table
- id
- message
- reply