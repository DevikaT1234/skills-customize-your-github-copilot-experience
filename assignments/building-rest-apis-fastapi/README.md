# 📘 Assignment: Building REST APIs with FastAPI

## 🎯 Objective

Learn how to build a small REST API with FastAPI by creating routes, validating request data, and returning JSON responses.

## 📝 Tasks

### 🛠️ Create a Basic API

#### Description
Set up a FastAPI application and add an endpoint that welcomes API users.

#### Requirements
Completed program should:

- Create a FastAPI application named `app`
- Add a `GET /` endpoint
- Return a JSON response containing a welcome message

### 🛠️ Build a Student Endpoint

#### Description
Create a route that accepts a student name as a path parameter and returns student information.

#### Requirements
Completed program should:

- Add a `GET /students/{student_name}` endpoint
- Return the student's name in a JSON response
- Use FastAPI path parameters rather than reading query strings

### 🛠️ Add Course Data

#### Description
Define a Pydantic model for a course and create an endpoint that accepts and returns course details.

#### Requirements
Completed program should:

- Create a Pydantic model named `Course`
- Include fields for `title`, `code`, and `credits`
- Add a `POST /courses` endpoint
- Return the submitted course data as JSON

### 🛠️ Add Validation

#### Description
Improve the API with input validation and an endpoint that returns a 404 response for unknown resources.

#### Requirements
Completed program should:

- Require `title` and `code` to be strings
- Require `credits` to be at least 1
- Add a `GET /courses/{course_code}` endpoint
- Return an appropriate 404 response when the course code is not found
