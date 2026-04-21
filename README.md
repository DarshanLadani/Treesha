# Task Management System (API + CLI)

A practical implementation of a Task Management system using FastAPI and Typer. This project shows how to build a clean REST API with data persistence and a CLI tool for daily usage.

## Tech Stack
- **Backend:** FastAPI (Python 3.8+)
- **Database:** SQLite + SQLAlchemy
- **Requests:** Python Requests

## Project Structure
```text
.
|-- app/
|   |-- routers/        # API route handlers
|   |-- crud.py         # DB operations logic
|   |-- database.py     # SQLAlchemy setup
|   |-- main.py         # App entry point
|   |-- models.py       # DB models
|   `-- schemas.py      # Pydantic models
|-- cli/
|   `-- main.py         # CLI tool
|-- requirements.txt
`-- README.md
```

## Getting Started

### 1. Install dependencies
I recommend using a virtual environment.
```bash
pip install -r requirements.txt
```

### 2. Run the API
Start the server using uvicorn. It will auto-create the `tasks.db` file on the first run.
```bash
python -m app.main
```
The API docs will be available at `http://127.0.0.1:8000/docs`.

### 3. Use the CLI
You can open another terminal and try these commands:

**Create a task:**
```bash
python -m cli.main add --title "Clean the room" --priority high
```

**List all tasks:**
```bash
python -m cli.main list-tasks
```

**Toggle status:**
```bash
python -m cli.main complete 1
```

**Delete a task:**
```bash
python -m cli.main delete 1
```

## Decisions & Assumptions
- **Pydantic v2:** Used the latest Pydantic features (like `model_dump` and `ConfigDict`) as it's the current industry standard.
- **Router Pattern:** Organized the API using `APIRouter` to keep `main.py` clean - easier to add more features later.
- **SQLite:** Chosen for simplicity. No extra setup (like Docker or Postgres) is needed for the reviewer.
- **CLI Validation:** Added basic connection checks to the CLI so it fails gracefully if the API isn't running.
- **Filtering:** Both the API and CLI support filtering by `status` and `priority`.
