from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="User API", version="1.0.0")


class User(BaseModel):
    username: str
    age: int
    email: str


@app.get("/user", response_model=User)
async def get_user() -> User:
    """Returns user data"""
    return User(username="john_doe", age=30, email="john@example.com")


