from fastapi import FastAPI
from pydantic import BaseModel
from database import collection

app = FastAPI()

class Student(BaseModel):
    name: str
    age: int
    course: str


@app.post("/add-student")
async def add_student(student: Student):
    result = await collection.insert_one(student.dict())
    return {"message": "Student added", "id": str(result.inserted_id)}


@app.get("/students")
async def get_students():
    students = []
    async for student in collection.find():
        student["_id"] = str(student["_id"])
        students.append(student)
    return students
