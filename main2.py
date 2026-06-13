from fastapi import FastAPI

app = FastAPI()

@app.get("/users/{user_id}")
def get_user(user_id):
    return {"user_id": user_id} # this is dynamic url, we can pass any user_id and it will return the same.