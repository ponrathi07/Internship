
import logging

from fastapi import APIRouter, Depends, HTTPException, status
import sqlite3

from database import get_db
from schemas import StudentCreate, StudentResponse
import crud

router = APIRouter()
logger = logging.getLogger(__name__)


@router.post(
    "/students",
    response_model=StudentResponse,
    status_code=status.HTTP_201_CREATED
)
def add_student(
    student: StudentCreate,
    connection: sqlite3.Connection = Depends(get_db)
):
    try:
        return crud.create_student(connection, student)
    except sqlite3.Error:
        logger.exception("Unable to add student")
        raise HTTPException(
            status_code=500,
            detail="Unable to save student"
        )


@router.get("/students", response_model=list[StudentResponse])
def get_students(connection: sqlite3.Connection = Depends(get_db)):
    try:
        return crud.get_all_students(connection)
    except sqlite3.Error:
        logger.exception("Unable to retrieve students")
        raise HTTPException(
            status_code=500,
            detail="Unable to retrieve students"
        )


@router.get("/students/{student_id}", response_model=StudentResponse)
def get_student(
    student_id: int,
    connection: sqlite3.Connection = Depends(get_db)
):
    student = crud.get_student(connection, student_id)

    if student is None:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    return student


@router.put("/students/{student_id}", response_model=StudentResponse)
def update_student(
    student_id: int,
    student: StudentCreate,
    connection: sqlite3.Connection = Depends(get_db)
):
    existing = crud.get_student(connection, student_id)

    if existing is None:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    return crud.update_student(connection, student_id, student)


@router.delete("/students/{student_id}")
def delete_student(
    student_id: int,
    connection: sqlite3.Connection = Depends(get_db)
):
    deleted = crud.delete_student(connection, student_id)

    if not deleted:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    return {"message": "Student deleted successfully"}
