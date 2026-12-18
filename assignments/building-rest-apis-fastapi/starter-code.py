# Starter Code for Building REST APIs with FastAPI

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI()

courses = {}


class Course(BaseModel):
    title: str
    code: str
    credits: int = Field(ge=1)


@app.get("/")
def read_root():
    # TODO: Return a welcome message as JSON
    pass


@app.get("/students/{student_name}")
def read_student(student_name: str):
    # TODO: Return the student name as JSON
    pass


@app.post("/courses")
def create_course(course: Course):
    # TODO: Store the course and return the submitted course data
    courses[course.code] = course
    return course


@app.get("/courses/{course_code}")
def read_course(course_code: str):
    # TODO: Return the matching course or raise an HTTP 404 exception
    course = courses.get(course_code)
    if course is None:
        raise HTTPException(status_code=404, detail="Course not found")
    return course
