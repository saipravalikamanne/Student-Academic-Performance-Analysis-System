
from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database.session import get_db
from app.models.student import Student as StudentModel
from app.schemas.student import StudentCreate, StudentResponse

app = FastAPI()


@app.get("/")
def home():
    return {"message": "Welcome to Student Academic Performance Analysis System"}


# GET: Retrieve all students
@app.get("/students", response_model=list[StudentResponse])
def get_students(db: Session = Depends(get_db)):
    students = db.query(StudentModel).all()
    return students


# POST: Add a new student
@app.post("/students", response_model=StudentResponse)
def add_student(student: StudentCreate, db: Session = Depends(get_db)):

    new_student = StudentModel(
        id=student.id,
        name=student.name,
        marks=student.marks
    )

    db.add(new_student)
    db.commit()
    db.refresh(new_student)

    return new_student


# PUT: Update an existing student
@app.put("/students/{student_id}", response_model=StudentResponse)
def update_student(
    student_id: int,
    student: StudentCreate,
    db: Session = Depends(get_db)
):
    if student_id != student.id:
        raise HTTPException(
            status_code=400,
            detail="Student ID mismatch"
        )

    existing_student = db.query(StudentModel).filter(
        StudentModel.id == student_id
    ).first()

    if existing_student is None:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    existing_student.name = student.name
    existing_student.marks = student.marks

    db.commit()
    db.refresh(existing_student)

    return existing_student


# DELETE: Remove a student
@app.delete("/students/{student_id}")
def delete_student(
    student_id: int,
    db: Session = Depends(get_db)
):
    student = db.query(StudentModel).filter(
        StudentModel.id == student_id
    ).first()

    if student is None:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    db.delete(student)
    db.commit()

    return {"message": "Student deleted successfully"}
