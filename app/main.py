
from fastapi import FastAPI

from app.database import engine, Base
from app.models.student import Student
from app.routers.student import router as student_router


# Create database tables
Base.metadata.create_all(bind=engine)


# Initialize FastAPI application
app = FastAPI(
    title="Student Course Registration API",
    description="API for managing university student records",
    version="1.0.0"
)


# Register student router
app.include_router(student_router)


# Home route
@app.get("/")
def home():
    return {
        "message": "Welcome to Student Course Registration API"
    }
