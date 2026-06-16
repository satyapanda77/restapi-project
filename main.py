from fastapi import FastAPI

app = FastAPI()

# Temporary in-memory database
students = []

# CREATE (POST)
@app.post("/students")
def add_student(student: dict):
    students.append(student)
    return {"message": "added", "data": student}

# READ (GET)
@app.get("/students")
def get_students():
    return students

# READ by ID
@app.get("/students/{student_id}")
def get_student(student_id: int):
    if student_id < len(students):
        return students[student_id]
    return {"error": "Student not found"}

# UPDATE (PUT)
@app.put("/students/{student_id}")
def update_student(student_id: int, student: dict):
    if student_id < len(students):
        students[student_id] = student
        return {"message": "Updated successfully"}
    return {"error": "Student not found"}

# DELETE
@app.delete("/students/{student_id}")
def delete_student(student_id: int):
    if student_id < len(students):
        students.pop(student_id)
        return {"message": "Deleted successfully"}
    return {"error": "Student not found"}