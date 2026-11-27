
from pydantic import BaseModel, EmailStr, Field, ConfigDict


# Schema for creating a student
class StudentCreate(BaseModel):
    student_id: int = Field(gt=0)
    full_name: str = Field(min_length=3, max_length=100)
    email: EmailStr
    department: str = Field(min_length=2, max_length=100)
    semester: int = Field(ge=1, le=8)


# Schema for updating a student
class StudentUpdate(BaseModel):
    full_name: str | None = Field(default=None, min_length=3, max_length=100)
    email: EmailStr | None = None
    department: str | None = Field(default=None, min_length=2, max_length=100)
    semester: int | None = Field(default=None, ge=1, le=8)


# Schema for displaying student information
class StudentResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    student_id: int
    full_name: str
    email: EmailStr
    department: str
    semester: int
