# PythonProject — Employee Directory API

A small Python + Flask project for learning backend development and explaining full-stack concepts in interviews.

## What it does

- List employees
- Get one employee by ID
- Add an employee
- Update an employee
- Delete an employee
- Validate input and return appropriate HTTP status codes

This first version uses in-memory storage, so data resets when the server restarts. This keeps the demo simple while you learn Python and REST APIs.

## Run locally

### 1. Create and activate a virtual environment

**Windows PowerShell**
```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

**Windows Command Prompt**
```bat
python -m venv .venv
.venv\Scripts\activate.bat
```

**macOS / Linux**
```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 2. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 3. Start the API

```bash
python app.py
```

The API runs at http://127.0.0.1:5000.

## API endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/health` | Health check |
| GET | `/api/employees` | List employees |
| GET | `/api/employees/1` | Get employee 1 |
| POST | `/api/employees` | Create employee |
| PUT | `/api/employees/1` | Update employee 1 |
| DELETE | `/api/employees/1` | Delete employee 1 |

Example POST body:

```json
{
  "name": "Nayeem",
  "role": "Technical Lead",
  "department": "Engineering"
}
```

## Test

```bash
python -m pytest
```

Use Postman, Thunder Client or curl to call the endpoints.

## Project structure

```text
pythonproject/
├── app.py
├── requirements.txt
├── pytest.ini
├── tests/
│   └── test_app.py
└── README.md
```

## How to explain it in an interview

"I built a small Employee Directory REST API using Python and Flask. I used dictionaries to represent employee records and implemented CRUD operations with GET, POST, PUT and DELETE. I added request validation, appropriate HTTP status codes and automated API tests using pytest. I kept the first version in memory to make the demo easy to run. For production, I would add a relational database, authentication, pagination, structured logging, monitoring and deployment configuration."

## Production improvements

- Replace in-memory storage with PostgreSQL or MySQL.
- Add database migrations and indexes.
- Add authentication and role-based authorization.
- Add pagination, filtering and sorting.
- Add structured logging, monitoring and rate limiting.
- Use environment-based configuration and a production WSGI server.
