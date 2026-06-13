from fastapi import FastAPI

app = FastAPI()

@app.get("/users/{user_id}")
def get_user(user_id: int):# we can specify the type of user_id as int, if we pass a string it will give an error.
    return {"user_id": user_id}

# int is also validation