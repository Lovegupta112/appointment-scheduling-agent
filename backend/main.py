from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()


class User(BaseModel):
    name: str
    email: str
    age: int


# def greet():
#     print("good morning dev LG")
#
#
# greet()


@app.get("/")
def server_health():
    return {"message": "Hello World"}


@app.get("/users/{user_id}")
def get_user_details(user_id: int):
    return {"id": user_id}


@app.post("/users")
def insert_user(user: User):
    return user
