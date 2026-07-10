from fastapi import FastAPI, HTTPException, Path
from pydantic import BaseModel
app=FastAPI()

class Student(BaseModel):
    id: int
    name: str
    age: int
    gender: str
    branch: str
    year: int
    cgpa: float
    email: str
    city: str


students = [
    {
        "id": 1,
        "name": "Mohan Singh",
        "age": 20,
        "gender": "Male",
        "branch": "EEE",
        "year": 3,
        "cgpa": 8.42,
        "email": "mohan.singh@example.com",
        "city": "Pune"
    },
    {
        "id": 2,
        "name": "Rahul Sharma",
        "age": 21,
        "gender": "Male",
        "branch": "CSE",
        "year": 4,
        "cgpa": 8.91,
        "email": "rahul.sharma@example.com",
        "city": "Delhi"
    },
    {
        "id": 3,
        "name": "Priya Singh",
        "age": 20,
        "gender": "Female",
        "branch": "ECE",
        "year": 3,
        "cgpa": 9.12,
        "email": "priya.singh@example.com",
        "city": "Lucknow"
    },
    {
        "id": 4,
        "name": "Aman Verma",
        "age": 22,
        "gender": "Male",
        "branch": "Mechanical",
        "year": 4,
        "cgpa": 7.86,
        "email": "aman.verma@example.com",
        "city": "Jaipur"
    },
    {
        "id": 5,
        "name": "Sneha Joshi",
        "age": 19,
        "gender": "Female",
        "branch": "Civil",
        "year": 2,
        "cgpa": 8.25,
        "email": "sneha.joshi@example.com",
        "city": "Mumbai"
    },
    {
        "id": 6,
        "name": "Karan Mehta",
        "age": 21,
        "gender": "Male",
        "branch": "IT",
        "year": 3,
        "cgpa": 8.74,
        "email": "karan.mehta@example.com",
        "city": "Ahmedabad"
    },
    {
        "id": 7,
        "name": "Neha Kapoor",
        "age": 20,
        "gender": "Female",
        "branch": "EEE",
        "year": 3,
        "cgpa": 8.58,
        "email": "neha.kapoor@example.com",
        "city": "Chandigarh"
    },
    {
        "id": 8,
        "name": "Arjun Nair",
        "age": 22,
        "gender": "Male",
        "branch": "Chemical",
        "year": 4,
        "cgpa": 7.95,
        "email": "arjun.nair@example.com",
        "city": "Kochi"
    },
    {
        "id": 9,
        "name": "Ananya Das",
        "age": 19,
        "gender": "Female",
        "branch": "CSE",
        "year": 2,
        "cgpa": 9.28,
        "email": "ananya.das@example.com",
        "city": "Kolkata"
    },
    {
        "id": 10,
        "name": "Vikram Rao",
        "age": 21,
        "gender": "Male",
        "branch": "ECE",
        "year": 4,
        "cgpa": 8.33,
        "email": "vikram.rao@example.com",
        "city": "Hyderabad"
    }
]

@app.get("/")
def home():
    return {"message":"Welcome to Student Management API"}

@app.get("/students")
def get_all_students():
    return students

@app.get("/students/{student_id}")
def get_student(student_id: int=Path(..., description="Enter id of student you want", ge=1)):
    for student in students:
        if student["id"]==student_id:
            return student
    raise HTTPException(status_code=404, detail=f'{student_id} not found')

@app.post("/students")
def add_student(student: Student):

    for existing_student in students:
        if existing_student["id"] == student.id:
            raise HTTPException(
                status_code=400,
                detail=f"Student with ID {student.id} already exists."
            )

    students.append(student.model_dump())

    return {
        "message": "Student added successfully.",
        "student": student
    }


@app.put("/students/{student_id}")
def update_student(
    student_id: int = Path(
        ...,
        title="Student ID",
        description="Enter the ID of the student you want to update",
        ge=1
    ),
    student: Student = ...
):
    # Check if URL ID and Request Body ID are the same
    if student_id != student.id:
        raise HTTPException(
            status_code=400,
            detail="Student ID in URL and request body must match."
        )

    # Search for the student
    for index, existing_student in enumerate(students):
        if existing_student["id"] == student_id:
            students[index] = student.model_dump()

            return {
                "message": "Student updated successfully.",
                "student": student
            }

    # If student is not found
    raise HTTPException(
        status_code=404,
        detail=f"Student with ID {student_id} not found."
    )
















