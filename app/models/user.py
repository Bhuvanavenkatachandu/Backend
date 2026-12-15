"""SQLAlchemy ORM models for the application.

This file defines the database table structure using Python classes.
"""

from sqlalchemy import Column, Integer, String

# Import Base so this model can register itself with SQLAlchemy's metadata.
from app.config.database import Base


# ORM model mapped to the "users" table in PostgreSQL.
# Each class attribute below becomes a column in that table.
class User(Base):
    # The actual table name in the database.
    __tablename__ = "users"

    # Primary key column: uniquely identifies each user.
    # index=True makes lookups by id faster.
    id = Column(Integer, primary_key=True, index=True)

    # User's name. Required (nullable=False) and limited to 50 characters.
    name = Column(String(50), nullable=False)

    # User's age. Optional (nullable=True), so it can be NULL in the database.
    age = Column(Integer, nullable=True)
