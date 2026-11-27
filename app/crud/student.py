
from sqlalchemy.orm import Session

from app.models.student import Student
from app.schemas.student import StudentCreate, StudentUpdate


# 1. CREATE STUDENT
def create_student(db: Session, student: StudentCreate):

    db_student = Student(**student.model_dump())

    db.add(db_student)
    db.commit()
    db.refresh(db_student)

    return db_student


# 2. GET ALL STUDENTS
def get_students(
    db: Session,
    department: str | None = None,
    semester: int | None = None
):

    query = db.query(Student)

    if department:
        query = query.filter(
            Student.department.ilike(department)
        )

    if semester is not None:
        query = query.filter(
            Student.semester == semester
        )

    return query.all()


# 3. GET STUDENT BY ID
def get_student(db: Session, student_id: int):

    return db.query(Student).filter(
        Student.student_id == student_id
    ).first()


# 4. GET STUDENT BY EMAIL
def get_student_by_email(db: Session, email: str):

    return db.query(Student).filter(
        Student.email == email
    ).first()


# 5. UPDATE STUDENT
def update_student(
    db: Session,
    student_id: int,
    student: StudentUpdate
):

    db_student = get_student(db, student_id)

    if db_student is None:
        return None

    update_data = student.model_dump(
        exclude_unset=True,
        exclude_none=True
    )

    for key, value in update_data.items():
        setattr(db_student, key, value)

    db.commit()
    db.refresh(db_student)

    return db_student


# 6. DELETE STUDENT
def delete_student(db: Session, student_id: int):

    db_student = get_student(db, student_id)

    if db_student is None:
        return None

    db.delete(db_student)
    db.commit()

    return db_student


# 7. COUNT STUDENTS
def count_students(db: Session):

    return db.query(Student).count()
