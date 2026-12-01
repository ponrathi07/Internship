
from fastapi import APIRouter, HTTPException
import pandas as pd

router = APIRouter()

def get_students():
    return pd.read_csv("clean.csv")


# Get student using ID
@router.get("/students/{id}")
def get_student(id: int):

    df = get_students()

    student = df[df["student_id"] == id]

    if student.empty:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    return student.to_dict(orient="records")[0]


# Get students using department
@router.get("/students")
def get_students_by_department(dept: str = None):

    df = get_students()

    if dept:
        df = df[df["dept"].str.upper() == dept.upper()]

    return df.to_dict(orient="records")
