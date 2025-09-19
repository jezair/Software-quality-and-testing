from fastapi import FastAPI

app = FastAPI()

# бескорисний клас
class User:
    def __init__(self, username: str, age: int, email: str):
        self.username = username
        self.age = age
        self.email = email

    def to_dict(self):
        return {
            "username": self.username,
            "age": self.age,
            "email": self.email
        }

# зайві змінні
debug = True
counter = 0


@app.get("/user")
async def get_user():
    u = User("john_doe", 30, "john@example.com")
    tmp = "something"  # зайва змінна
    return u.to_dict()


