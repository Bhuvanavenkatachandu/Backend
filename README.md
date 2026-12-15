# Backend (Users API)

A small backend REST API built with **FastAPI** and **PostgreSQL** that manages `users` (create, read, update, delete). This project was built as a learning/practice backend to understand how a real API is structured end-to-end: routing, request validation, database models, sessions, and schema migrations.

## What this project does

- Exposes a simple **Users API** with CRUD endpoints:
  - `POST /users/` — create a user
  - `GET /users/` — list all users
  - `GET /users/{user_id}` — get a user by id
  - `PUT /users/{user_id}` — update a user
  - `DELETE /users/{user_id}` — delete a user
- Includes a health-check endpoint: `GET /` → `{"message": "Users API is running"}`
- Stores data in a **PostgreSQL** database using SQLAlchemy ORM models.
- Tracks database schema changes with **Alembic** migrations.

## Why these technologies

- **FastAPI** — a modern Python web framework for building APIs quickly. It gives automatic request validation, clear routing, and interactive API docs (`/docs`) out of the box.
- **Pydantic (schemas)** — validates incoming request data and defines the API response shape, so bad input is rejected early and the API contract stays separate from the database model.
- **SQLAlchemy (ORM)** — maps Python classes to database tables (`app/models/user.py`), so database records can be worked with as Python objects instead of writing raw SQL for every operation.
- **PostgreSQL + psycopg2** — a reliable relational database for persistent storage; `psycopg2-binary` is the PostgreSQL driver used by SQLAlchemy.
- **Alembic** — handles database migrations (versioned schema changes). Instead of manually altering tables, migrations record how the schema evolved (e.g. creating the `users` table, then adding the `age` column).
- **python-dotenv** — loads configuration (like `DATABASE_URL`) from a local `.env` file so secrets are not hard-coded in source.
- **Uvicorn** — the ASGI server that runs the FastAPI app.

## Project structure

```text
.
├── app/
│   ├── main.py              # FastAPI app entry point; registers routers
│   ├── config/
│   │   └── database.py      # Engine, session factory, Base, and get_db dependency
│   ├── models/
│   │   └── user.py          # SQLAlchemy User model (users table)
│   ├── schemas/
│   │   └── user.py          # Pydantic schemas (create/update/response)
│   └── routers/
│       └── user.py          # /users CRUD endpoints
├── alembic/                 # Migration environment
│   └── versions/            # Migration scripts (schema history)
├── alembic.ini              # Alembic configuration
├── requirements.txt         # Python dependencies
├── learn-backend.html       # Personal learning notes
└── .env                     # Local environment variables (NOT committed)
```

## How it works (request flow)

1. A request hits a route in `app/routers/user.py` (e.g. `POST /users/`).
2. FastAPI validates the request body against a Pydantic schema (`UserCreate` / `UserUpdate`).
3. The route gets a database session via the `get_db` dependency (`app/config/database.py`), which opens a session per request and always closes it afterwards.
4. The route uses the SQLAlchemy `User` model (`app/models/user.py`) to query/insert/update/delete rows in PostgreSQL.
5. The result is returned and serialized using the `UserResponse` schema.

## How it was built (step by step)

1. **Set up the FastAPI app** (`app/main.py`) with a root health-check endpoint.
2. **Configured the database connection** (`app/config/database.py`) using SQLAlchemy's engine + session factory, reading `DATABASE_URL` from a `.env` file.
3. **Defined the data model** (`app/models/user.py`) as a `User` table with `id`, `name`, and `age`.
4. **Defined Pydantic schemas** (`app/schemas/user.py`) to validate input (`UserCreate`, `UserUpdate`) and shape responses (`UserResponse`).
5. **Implemented CRUD routes** (`app/routers/user.py`) for creating, listing, fetching, updating, and deleting users.
6. **Initialized Alembic** and created migrations to version the schema:
   - `14a1a0c78df4` — create the `users` table
   - `a4e789f544d3` — add the `age` column to the `users` table

## Setup and run locally

### 1. Clone and create a virtual environment

```bash
git clone https://github.com/Bhuvanavenkatachandu/Backend.git
cd Backend
python -m venv venv
source venv/bin/activate   # macOS/Linux
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Configure environment variables

Create a `.env` file in the project root (this file is git-ignored):

```env
DATABASE_URL=postgresql://<user>:<password>@localhost:5432/<database_name>
```

Make sure the PostgreSQL database exists.

### 4. Run database migrations

```bash
alembic upgrade head
```

### 5. Start the API server

```bash
uvicorn app.main:app --reload
```

The API will be available at:

- API: `http://127.0.0.1:8000/`
- Interactive docs (Swagger UI): `http://127.0.0.1:8000/docs`

## Example request

```bash
curl -X POST "http://127.0.0.1:8000/users/" \
  -H "Content-Type: application/json" \
  -d '{"name": "Alice", "age": 25}'
```

## Notes

- `.env` and `venv/` are intentionally excluded from git (see `.gitignore`) to avoid committing secrets and local environment files.
- `learn-backend.html` contains personal notes used while learning the concepts behind this project.
