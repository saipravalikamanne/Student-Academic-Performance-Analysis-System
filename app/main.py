from fastapi import FastAPI
from pydantic import BaseModel

app=FastAPI()

class Student(BaseModel):
    id: int
    name: str
    marks: int

students={}

@app.get("/")
def home():
    return {"message":"welcome to Student Result Management System"}

@app.get("/student")
def student():
    return students

@app.post("/student")
def add_student(student: Student):
    students[student.id]=student.model_dump()
    return{
        "message":"student added successfully",
        "student":students[student.id]
        }

@app.put("/student/{student_id}")
def update_student(student_id: int, student: Student):
    if student_id != student.id:
        return {"message": "student id mismatch"}
    if student_id in students:
        students[student_id] = student.model_dump()
        return {
            "message": "student updated successfully",
            "student": students[student_id]
        }
    else:
        return {"message": "student not found"}

@app.delete("/student/{student_id}")
def delete_student(student_id:int):
    if student_id in students:
        del students[student_id]
        return{"message":"student deleted successfully"}
    else:
        return{"message":"student not found"}