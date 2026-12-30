# FastAPI Student Management API

A learning project built to practice backend development using **Python, FastAPI, PostgreSQL, SQLAlchemy 2.0, and Alembic**.

## Tech Stack

- **Python** — Backend programming
- **FastAPI** — REST API development
- **PostgreSQL** — Relational database
- **SQLAlchemy 2.0** — ORM and database operations
- **Pydantic** — Request validation and response schemas
- **Alembic** — Database schema migrations
- **python-dotenv** — Environment variable management

## Features

- Create, retrieve, update, and delete student records
- Filter students by name, department, and minimum age
- Pagination using limit and skip
- Request validation using Pydantic
- PostgreSQL database integration
- SQLAlchemy ORM-based database operations
- Database session management with FastAPI dependencies
- Database schema migrations using Alembic
- HTTP error handling for missing records and duplicate emails

## Project Structure

```text
fastapi-prac/
├── alembic/
│   ├── versions/
│   │   └── a64397d7ec7b_*.py
│   ├── env.py
│   ├── README
│   └── script.py.mako
├── routes/
├── .gitignore
├── alembic.ini
├── database.py
├── db_models.py
├── main.py
├── models.py
├── requirements.txt
└── README.md
```
## Setup and Installation

### 1. Clone the repository

```bash
git clone https://github.com/soham-can/fastapi-student-management-api.git
cd fastapi-student-management-api
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the project root:

```env
DATABASE_URL=postgresql+psycopg://postgres:YOUR_PASSWORD@localhost:5432/student_db
```

Replace `YOUR_PASSWORD` with your PostgreSQL password.

Make sure PostgreSQL is running and the `student_db` database exists.

### 5. Apply database migrations

```bash
alembic upgrade head
```

### 6. Start the development server

```bash
uvicorn main:app --reload
```

## API Documentation

Once the server is running, access:

- Swagger UI: http://127.0.0.1:8000/docs
- ReDoc: http://127.0.0.1:8000/redoc

## Learning Objectives

This project was developed to gain practical experience with:

- REST API design and HTTP methods
- FastAPI routing and dependency injection
- Pydantic validation
- Relational database concepts
- SQLAlchemy ORM and database sessions
- PostgreSQL integration
- Alembic migrations
- Environment variable management

## Project Status

A learning project developed as part of my Python backend development journey. Additional features and production practices will be introduced as I continue learning.

