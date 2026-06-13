from fastapi import FastAPI
from pydantic import BaseModel 

app = FastAPI()

class User(BaseModel):
    name: str
    age: int

@app.post("/create users")
def create_user(user: User):
    return {
        "message": "User created",
        "data": user
    }# output in postman is in JSON