from pathlib import Path

from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles

from app.routes.auth_routes import router as auth_router      
from app.routes.student_routes import router as student_router


app = FastAPI(
    title="Student Management API",
    description="Student CRUD API with Image Upload",
    version="1.0.0",
)


# Create uploads folder
UPLOAD_DIR = Path("uploads")
UPLOAD_DIR.mkdir(parents=True, exist_ok=True)


# Serve uploaded images
app.mount(
    "/uploads",
    StaticFiles(directory=str(UPLOAD_DIR)),
    name="uploads",
)


# Register routes
app.include_router(auth_router)                              
app.include_router(student_router)


@app.get("/")
async def home():
    return {
        "message": "Student Management API is running"
    }