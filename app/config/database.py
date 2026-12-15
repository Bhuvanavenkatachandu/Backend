"""Database setup: engine, session factory, ORM base, and the get_db dependency.

Why this file exists:
- Centralizes database configuration in one place.
- Creates a reusable session for each request.
- Provides the Base class that all ORM models inherit from.
"""

import os

from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

# Load variables from the local .env file into environment variables.
# This lets us read secrets like DATABASE_URL without hard-coding them.
load_dotenv()

# Read the Postgres connection string from the environment.
# Example: postgresql://user:password@localhost:5432/mydb
DATABASE_URL = os.getenv("DATABASE_URL")

# Create the SQLAlchemy engine (the core connection manager to the database).
# pool_pre_ping=True checks if a connection is still alive before using it,
# which helps avoid "stale connection" errors.
engine = create_engine(
    DATABASE_URL,
    pool_pre_ping=True,
)

# Create a session factory. A "session" is used to talk to the database.
# autocommit=False -> we control when changes are saved (db.commit()).
# autoflush=False   -> changes are not auto-sent before queries unless needed.
# bind=engine       -> this session factory uses our configured engine.
sessionlocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine,
)

# Base class for ORM models (e.g., User).
# SQLAlchemy uses this to map Python classes to database tables.
Base = declarative_base()


# FastAPI dependency that provides a database session to a route.
# "yield" gives the session to the route, then the finally block always closes it.
# This prevents connection leaks.
def get_db():
    db = sessionlocal()
    try:
        # Provide the session to the route handler.
        yield db
    except Exception:
        # If something goes wrong, undo any pending DB changes for this session.
        db.rollback()
        raise
    finally:
        # Always close the session after the request is finished.
        db.close()
