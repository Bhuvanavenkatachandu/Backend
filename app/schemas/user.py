"""Pydantic schemas for request validation and response serialization.

Why schemas are needed:
- They validate incoming data (so bad input is rejected early).
- They control what data is returned by the API.
- They keep the API contract separate from the database model.
"""

from pydantic import BaseModel, ConfigDict


# Schema for creating a new user (request body for POST /users).
# Only the fields a client is allowed to send are included here.
class UserCreate(BaseModel):
    name: str
    age: int | None = None  # Age is optional; defaults to None if not provided.


# Schema for updating an existing user (request body for PUT /users/{id}).
# Kept separate so create/update rules can evolve independently.
class UserUpdate(BaseModel):
    name: str
    age: int | None = None


# Schema for data returned by the API.
# This defines the response shape sent back to the client.
class UserResponse(BaseModel):
    # Allows Pydantic to read values from SQLAlchemy model objects (attributes),
    # not just from dictionaries. Needed when returning ORM objects directly.
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    age: int | None
