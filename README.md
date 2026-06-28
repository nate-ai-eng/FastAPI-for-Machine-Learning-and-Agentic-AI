# FastAPI for AI & ML Projects

A learning repository for building and deploying APIs with **FastAPI**, covering REST design, database integration, authentication, testing, and ML model serving.

## Overview

This repo is organized as progressive modules—from Python fundamentals through production-style FastAPI applications. Each top-level folder is a self-contained lesson or mini-project.

| Module | Topic |
|--------|-------|
| `01-CRUD-Practice-CampusX` | Basic CRUD with FastAPI |
| `03-Basics-ml-Project-with-Docker` | ML prediction API + Docker |
| `05-End-To-End-FastAPI-SqlModel-ORM-PG4` | SQLModel, PostgreSQL, JWT auth |
| `06-Alembic-All-You-Need` | Database migrations |
| `07-PyTest` | API and unit testing |
| `08-End-To-End-Productions-Projects` | Full-stack project examples |
| `09-Redis-All-You-Need` | Caching with Redis |

The most complete reference implementation lives in:

`05-End-To-End-FastAPI-SqlModel-ORM-PG4/03-CRUD-With-PG_db/`

## Tech Stack

- **FastAPI** — API framework
- **Uvicorn** — ASGI server
- **SQLModel / SQLAlchemy** — ORM
- **PostgreSQL** — Primary database
- **Pydantic** — Request/response validation
- **PyJWT / Passlib** — Authentication
- **Pytest** — Testing
- **Docker** — Containerization (selected modules)
- **scikit-learn, pandas** — ML examples

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/nate-ai/FastAPI-for-Machine-Learning-and-Agentic-Ai.git
cd FastAPI-for-Machine-Learning-and-Agentic-Ai
```

### 2. Create a virtual environment

```bash
python -m venv venv
# Windows
venv\Scripts\activate
# macOS / Linux
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the book + auth API

```bash
cd 05-End-To-End-FastAPI-SqlModel-ORM-PG4/03-CRUD-With-PG_db
cp .env.example .env   # then edit with your database credentials
uvicorn src:app --reload
```

Open [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs) for the interactive API docs.

### Reference API endpoints

| Method | Path | Description |
|--------|------|-------------|
| `GET` | `/health` | Health check |
| `POST` | `/api/v1/auth/signup` | Register a user |
| `POST` | `/api/v1/auth/login` | Login and receive JWT tokens |
| `GET` | `/api/v1/auth/me` | Current user profile (Bearer token) |
| `GET` | `/api/v1/auth/refresh_token` | Issue a new access token |
| `GET` | `/api/v1/books/all?skip=0&limit=20&title=` | List books (paginated, optional title search) |

## Testing

```bash
pytest 07-PyTest/
```

Individual modules may include their own tests or runnable scripts—check each folder's contents.

## Learning Resources

- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [Full Stack FastAPI PostgreSQL](https://github.com/tiangolo/full-stack-fastapi-postgresql)
- [Deployment with Docker & FastAPI](https://testdriven.io/blog/fastapi-docker/)
- [LangChain Documentation](https://docs.langchain.com/)

## Author

***Al-Nate*** — [GitHub](https://github.com/nate-ai) · [LinkedIn](https://www.linkedin.com/in/nate-ai)

## License

MIT — see [LICENSE](LICENSE).
