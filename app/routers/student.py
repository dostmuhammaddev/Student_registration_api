
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.crud import student as crud
from app.schemas.student import (
    StudentCreate,
    StudentUpdate,
    StudentResponse
)

router = APIRouter(
    prefix="/students",
    tags=["Students"]
)


# 1. CREATE STUDENT
@router.post(
    "/",
    response_model=StudentResponse,
    status_code=status.HTTP_201_CREATED
)
def create_student(
    student: StudentCreate,
    db: Session = Depends(get_db)
):

    # Check duplicate student ID
    existing_id = crud.get_student(db, student.student_id)

    if existing_id:
        raise HTTPException(
            status_code=409,
            detail="Student ID already exists"
        )

    # Check duplicate email
    existing_email = crud.get_student_by_email(
        db, str(student.email)
    )

    if existing_email:
        raise HTTPException(
            status_code=409,
            detail="Email already registered"
        )

    return crud.create_student(db, student)


# 2. GET ALL STUDENTS
@router.get("/", response_model=list[StudentResponse])
def get_all_students(
    department: str | None = None,
    semester: int | None = None,
    db: Session = Depends(get_db)
):

    return crud.get_students(db, department, semester)


# 3. COUNT STUDENTS
@router.get("/count")
def count_students(db: Session = Depends(get_db)):

    return {
        "total_students": crud.count_students(db)
    }


# 4. SEARCH STUDENTS BY DEPARTMENT
@router.get("/search", response_model=list[StudentResponse])
def search_students(
    department: str,
    db: Session = Depends(get_db)
):

    return crud.get_students(db, department=department)


# 5. GET STUDENT BY ID
@router.get("/{student_id}", response_model=StudentResponse)
def get_student(
    student_id: int,
    db: Session = Depends(get_db)
):

    student = crud.get_student(db, student_id)

    if student is None:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    return student


# 6. UPDATE STUDENT
@router.patch("/{student_id}", response_model=StudentResponse)
def update_student(
    student_id: int,
    student: StudentUpdate,
    db: Session = Depends(get_db)
):

    existing_student = crud.get_student(db, student_id)

    if existing_student is None:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    update_data = student.model_dump(
        exclude_unset=True,
        exclude_none=True
    )

    if not update_data:
        raise HTTPException(
            status_code=400,
            detail="No update information provided"
        )

    # Check duplicate email
    if "email" in update_data:

        existing_email = crud.get_student_by_email(
            db, str(update_data["email"])
        )

        if (
            existing_email
            and existing_email.student_id != student_id
        ):
            raise HTTPException(
                status_code=409,
                detail="Email already registered"
            )

    return crud.update_student(db, student_id, student)


# 7. DELETE STUDENT
@router.delete("/{student_id}")
def delete_student(
    student_id: int,
    db: Session = Depends(get_db)
):

    student = crud.delete_student(db, student_id)

    if student is None:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    return {
        "message": "Student deleted successfully"
    }
