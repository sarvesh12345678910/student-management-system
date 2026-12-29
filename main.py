
from fastapi import FastAPI, Request, Depends
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse

from sqlalchemy.orm import Session
from sqlalchemy.exc import SQLAlchemyError

from model import Student, StudentDB
from database import get_db, Base, engine

app = FastAPI()

Base.metadata.create_all(bind=engine)


# ==================================
# GLOBAL VALIDATION EXCEPTION HANDLER
# ==================================

@app.exception_handler(RequestValidationError)
async def validation_exception_handler(request: Request, exc: RequestValidationError):

    errors = []

    for error in exc.errors():

        field = error["loc"][-1]
        error_type = error["type"]

        if error_type in ["int_type", "int_parsing", "string_type"]:
            message = "Invalid data type"

        elif error_type == "greater_than":
            message = "Value must be greater than 18"

        elif error_type == "less_than_equal":
            message = "Value must be 500 or less"

        elif error_type == "greater_than_equal":
            message = "Value is below the allowed limit"

        elif error_type == "string_too_short":
            message = "Text is too short"

        elif error_type == "string_too_long":
            message = "Text is too long"

        elif error_type == "missing":
            message = "Required field is missing"

        else:
            message = "Invalid input"

        errors.append({
            "type": error_type,
            "error": message,
            "location": str(field)
        })

    return JSONResponse(
        status_code=422,
        content={"errors": errors}
    )


# ==================================
# POST - ADD STUDENT
# ==================================

@app.post("/students")
def add_student(student: Student, db: Session = Depends(get_db)):

    place = "Adding student"

    try:

        new_student = StudentDB(
            name=student.name,
            age=student.age,
            department=student.department,
            marks=student.marks
        )

        db.add(new_student)

        place = "Saving changes"

        db.commit()

        db.refresh(new_student)

        return {
            "message": "Student added successfully",
            "student_id": new_student.id
        }

    except SQLAlchemyError as e:

        db.rollback()

        return JSONResponse(
            status_code=500,
            content={
                "type": type(e).__name__,
                "error": "Database operation failed",
                "location": place
            }
        )


# ==================================
# GET - DISPLAY ALL STUDENTS
# ==================================

@app.get("/students")
def get_students(db: Session = Depends(get_db)):

    place = "Fetching all students"

    try:

        students = db.query(StudentDB).all()

        return {
            "students": [
                {
                    "id": student.id,
                    "name": student.name,
                    "age": student.age,
                    "department": student.department,
                    "marks": student.marks
                }
                for student in students
            ]
        }

    except SQLAlchemyError as e:

        return JSONResponse(
            status_code=500,
            content={
                "type": type(e).__name__,
                "error": "Database operation failed",
                "location": place
            }
        )


# ==================================
# GET - SEARCH STUDENT BY ID
# ==================================

@app.get("/students/{student_id}")
def get_student(student_id: int, db: Session = Depends(get_db)):

    place = "Searching student"

    try:

        student = db.query(StudentDB).filter(
            StudentDB.id == student_id
        ).first()

        if student is None:

            return JSONResponse(
                status_code=404,
                content={
                    "type": "NotFoundError",
                    "error": "Student not found",
                    "location": "student_id"
                }
            )

        return {
            "student": {
                "id": student.id,
                "name": student.name,
                "age": student.age,
                "department": student.department,
                "marks": student.marks
            }
        }

    except SQLAlchemyError as e:

        return JSONResponse(
            status_code=500,
            content={
                "type": type(e).__name__,
                "error": "Database operation failed",
                "location": place
            }
        )


# ==================================
# PUT - UPDATE STUDENT
# ==================================

@app.put("/students/{student_id}")
def update_student(
    student_id: int,
    student: Student,
    db: Session = Depends(get_db)
):

    place = "Searching student"

    try:

        existing_student = db.query(StudentDB).filter(
            StudentDB.id == student_id
        ).first()

        if existing_student is None:

            return JSONResponse(
                status_code=404,
                content={
                    "type": "NotFoundError",
                    "error": "Student not found",
                    "location": "student_id"
                }
            )

        place = "Updating student"

        existing_student.name = student.name
        existing_student.age = student.age
        existing_student.department = student.department
        existing_student.marks = student.marks

        place = "Saving changes"

        db.commit()

        return {
            "message": "Student updated successfully"
        }

    except SQLAlchemyError as e:

        db.rollback()

        return JSONResponse(
            status_code=500,
            content={
                "type": type(e).__name__,
                "error": "Database operation failed",
                "location": place
            }
        )


# ==================================
# DELETE - DELETE STUDENT
# ==================================

@app.delete("/students/{student_id}")
def delete_student(student_id: int, db: Session = Depends(get_db)):

    place = "Searching student"

    try:

        student = db.query(StudentDB).filter(
            StudentDB.id == student_id
        ).first()

        if student is None:

            return JSONResponse(
                status_code=404,
                content={
                    "type": "NotFoundError",
                    "error": "Student not found",
                    "location": "student_id"
                }
            )

        place = "Deleting student"

        db.delete(student)

        place = "Saving changes"

        db.commit()

        return {
            "message": "Student deleted successfully"
        }

    except SQLAlchemyError as e:

        db.rollback()

        return JSONResponse(
            status_code=500,
            content={
                "type": type(e).__name__,
                "error": "Database operation failed",
                "location": place
            }
        )
