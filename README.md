# 📚 Book Catalog API

A complete **Book Catalog REST API** built using **FastAPI** and **SQLAlchemy** as part of a **Back-End Developer Internship task**.  
This project demonstrates real-world backend development practices including clean architecture, CRUD operations, bulk data handling, validation, and API documentation.

---

##  Project Objective

The objective of this project is to design and implement a backend API that can:

- Store book information
- Provide CRUD operations
- Handle multiple records efficiently
- Validate request data
- Expose well-documented REST endpoints

This task reflects **industry-level backend development standards** expected from a backend intern.

---

##  Features

- ➕ Add a single book
- ➕➕ Add multiple books in one request (bulk insert)
- 📥 Get all books
- 🔍 Get a book by ID
- ❌ Delete a book
- 📖 Auto-generated Swagger UI documentation
- 🗄️ SQLite database integration
- 🧪 Request validation & error handling

---

##  Tech Stack

- **Python 3.10+**
- **FastAPI**
- **SQLAlchemy**
- **SQLite**
- **Pydantic**
- **Uvicorn**

---

##  Project Structure
- Book_Catlog_Api_internship/
│
- ├── app/
- │ ├── init.py
- │ ├── main.py
- │ ├── database.py
- │ ├── models.py
- │ ├── schemas.py
- │ ├── crud.py
- │ └── routers/
- │ ├── init.py
- │ └── books.py
- │
- ├── books.db
- ├── requirements.txt
- └── README.md

## Run the Application
- uvicorn app.main:app --reload


**Server runs at:**

http://127.0.0.1:8000

# API Documentation (Swagger UI)

**FastAPI provides automatic interactive documentation.**
- Open in browser:

- http://127.0.0.1:8000/docs

# API Endpoints
**Add a Single Book**

**POST /books/**

- {
  - "title": "Clean Code",
  - "author": "Robert C. Martin",
  - "year": 2008,
  - "isbn": "9780132350884"
- }


## Add Multiple Books (Bulk Insert)

**POST /books/bulk**

- [
  - {
    - "title": "Clean Architecture", 
    - "author": "Robert C. Martin",
    - "year": 2017,
    - "isbn": "9780134494166"
  - },
  - {
    - "title": "The Pragmatic Programmer",
    - "author": "Andrew Hunt",
    - "year": 1999,
    - "isbn": "9780201616224"
  - }
- ]

## Get All Books

**GET /books/**


## 🔍 Get Book by ID

**GET /books/{book_id}**


##  Validation & Error Handling
**422 Unprocessable Content**

- Returned when request body does not match schema.

*Example causes:*

- Missing required fields

- Incorrect data types

- Invalid JSON format

*Example error response:*

- {
  - "detail": [
    - {
      - "loc": ["body", "year"],
      - "msg": "field required",
      - "type": "missing"
    - }
  - ]
- }

**404 Not Found**

**Returned when book ID does not exist.**

**Database Details**

- Database: SQLite

- File name: books.db

- ORM: SQLAlchemy

- Tables are auto-created on app startup

## Backend Architecture Explanation

- routers/ → API routes

- schemas.py → Request & response validation

- models.py → Database models

- crud.py → Business logic

- database.py → Database connection

- main.py → App entry point

- This separation improves maintainability and scalability.

## Testing the API

**You can test APIs using:**

**Swagger UI**

- Postman



- Example:

- curl -X GET http://127.0.0.1:8000/books/

## Conclusion

- This project demonstrates a complete backend workflow from database modeling to API testing.
- It follows best practices expected in backend internships and entry-level backend roles.