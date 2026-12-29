from fastapi import FastAPI
from routes.students import router as students_router

app = FastAPI(title="Student Management API", version="1.0.0",description="API for managing student records")
app.include_router(students_router)