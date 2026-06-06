# Task Management API

A REST API built with FastAPI and MySQL
that allows you to manage your daily tasks.

## Technologies Used
- Python
- FastAPI
- MySQL
- mysql-connector-python
- Uvicorn

## Project Structure
fastapi_project/
├── main.py         → all API routes
├── database.py     → MySQL connection
├── database.sql    → database setup
└── README.md

## How to Setup

### Step 1 — Install dependencies
pip install fastapi uvicorn mysql-connector-python

### Step 2 — Setup Database
mysql -u root -p
source database.sql

### Step 3 — Run Server
uvicorn main:app --reload

### Step 4 — Open API docs
http://127.0.0.1:8000/docs

## Database Table
tasks
- task_id (Primary Key)
- title
- description
- status (pending/completed)
- created_date

## Author
GitHub: https://github.com/codeWith-Ume