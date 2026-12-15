from fastapi import FastAPI

# Import the user router so we can register its endpoints (routes) with the app.
from app.routers.user import router as user_router

# Create the FastAPI application instance.
# "title" shows up in the automatic API docs (/docs).
app = FastAPI(title="Users API")

# Register the user router with the app.
# This makes all routes defined in app/routers/user.py available (e.g. /users).
app.include_router(user_router)


# Root endpoint: a simple health check to confirm the API is running.
# Visiting GET / returns this JSON response.
@app.get("/")
def root():
    return {"message": "Users API is running"}
