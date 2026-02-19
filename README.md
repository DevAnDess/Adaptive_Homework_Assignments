# Adaptive Homework Assignments — Backend

## Overview

This repository contains the backend of an adaptive educational platform.

The system provides:

- User registration and authentication (JWT-based)
- Role-based access control (student / teacher)
- Adaptive task recommendation based on student performance
- Automatic skill score updates
- Progress analytics
- OpenAPI (Swagger) documentation

---

## Technology Stack

- FastAPI
- SQLAlchemy
- SQLite (development database)
- JWT (python-jose)
- Passlib (pbkdf2_sha256)
- Uvicorn
- OpenAPI / Swagger

---

## Project Structure

```
backend/
 └── app/
     ├── api/          # API routes
     ├── models/       # Database models (ORM)
     ├── schemas/      # Pydantic schemas
     ├── db/           # Database connection
     ├── core/         # Configuration and security
     └── main.py       # Application entry point
```

---

## Requirements

- Python 3.11+

---

## Installation

### 1. Navigate to backend directory

```
cd backend
```

### 2. Create a virtual environment

Windows (PowerShell):

```
python -m venv .venv
.\.venv\Scripts\activate
```

macOS / Linux:

```
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```
pip install -r requirements.txt
```

---

## Environment Variables

Create a file:

```
backend/.env
```

Example configuration:

```
DATABASE_URL=sqlite:///./edtech.db
JWT_SECRET=change_me_please
JWT_ALG=HS256
ACCESS_TOKEN_EXPIRE_MIN=120
```

---

## Running the Server

From the `backend` directory:

```
python -m uvicorn app.main:app --reload
```

After startup:

Swagger documentation:

```
http://127.0.0.1:8000/docs
```

Health check:

```
http://127.0.0.1:8000/health
```

---

## Seeding Demo Tasks

To populate the database with example tasks:

```
cd backend
python seed.py
```

---

## Main Endpoints

### Authentication

```
POST /auth/register
POST /auth/login
```

### Student

```
GET /tasks/recommendation
POST /submissions
GET /progress/me
GET /progress/me/history
```

### Teacher

```
POST /teacher/tasks
GET /teacher/tasks
GET /progress/student/{student_id}
```

---

## Notes

- SQLite database (`edtech.db`) is created automatically on first run.
- The database file is excluded from version control.
- For production, PostgreSQL can be used by updating `DATABASE_URL`.
