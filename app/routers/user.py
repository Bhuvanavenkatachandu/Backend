"""User API routes.

This file defines the CRUD endpoints for users:
- Create a user
- List users
- Get one user
- Update a user
- Delete a user
"""

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

# get_db gives each request a database session (and closes it after).
from app.config.database import get_db
# User is the SQLAlchemy model (maps to the "users" table).
from app.models import User
# Schemas validate request data and shape response data.
from app.schemas import UserCreate, UserResponse, UserUpdate

# Create a router with a shared prefix and tag.
# prefix="/users" means all routes here start with /users.
# tags=["users"] groups these endpoints in the /docs UI.
router = APIRouter(prefix="/users", tags=["users"])


# CREATE: add a new user.
# POST /users/
# response_model controls the output shape; status_code returns 201 on success.
@router.post("/", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
def create_user(payload: UserCreate, db: Session = Depends(get_db)):
    # Build a new User ORM object from validated request data.
    user = User(name=payload.name, age=payload.age)

    # Add the object to the session (marks it for insert).
    db.add(user)
    # Commit the transaction to save it in the database.
    db.commit()
    # Refresh to load DB-generated values (like id) back into the object.
    db.refresh(user)

    # Return the created user (FastAPI serializes it using UserResponse).
    return user


# READ (all): get a list of users.
# GET /users/
@router.get("/", response_model=list[UserResponse])
def list_users(db: Session = Depends(get_db)):
    # Query all users and order by id for a stable, predictable result.
    return db.query(User).order_by(User.id).all()


# READ (one): get a single user by id.
# GET /users/{user_id}
@router.get("/{user_id}", response_model=UserResponse)
def get_user(user_id: int, db: Session = Depends(get_db)):
    # Look up the user by primary key/id.
    user = db.query(User).filter(User.id == user_id).first()

    # If no record exists, return a 404 error.
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")

    return user


# UPDATE: modify an existing user.
# PUT /users/{user_id}
@router.put("/{user_id}", response_model=UserResponse)
def update_user(user_id: int, payload: UserUpdate, db: Session = Depends(get_db)):
    # Find the user first; we can only update an existing record.
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")

    # Apply changes from the validated request body.
    user.name = payload.name
    user.age = payload.age

    # Save changes to the database.
    db.commit()
    # Refresh so the returned object reflects the stored state.
    db.refresh(user)
    return user


# DELETE: remove a user.
# DELETE /users/{user_id}
# 204 No Content means the delete succeeded but there is no response body.
@router.delete("/{user_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_user(user_id: int, db: Session = Depends(get_db)):
    # Find the user to delete.
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")

    # Mark for deletion and commit the transaction.
    db.delete(user)
    db.commit()

    # No body is returned for 204 responses.
    return None
