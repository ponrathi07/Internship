
from fastapi import APIRouter, Depends, HTTPException, status
from schemas import StudentIn, StudentOut
from dependencies import get_students_store

router = APIRouter()


@router.post(
    "/students",
    response_model=StudentOut,
    status_code=status.HTTP_201_CREATED
)
def add_student(
    student: StudentIn,
    students: list = Depends(get_students_store)
):
    for existing in students:
        if (
            existing["name"].lower() == student.name.lower()
            and existing["department"].lower() == student.department.lower()
        ):
            raise HTTPException(
                status_code=400,
                detail="Student already exists"
            )

    new_student = {
        "student_id": len(students) + 1,
        "name": student.name,
        "department": student.department,
        "marks": student.marks
    }

    students.append(new_student)
    return new_student


@router.get("/students", response_model=list[StudentOut])
def get_all_students(students: list = Depends(get_students_store)):
    return students


@router.get("/students/{student_id}", response_model=StudentOut)
def get_student(
    student_id: int,
    students: list = Depends(get_students_store)
):
    for student in students:
        if student["student_id"] == student_id:
            return student

    raise HTTPException(
        status_code=404,
        detail="Student not found"
    )
