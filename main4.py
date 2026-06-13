from fastapi import FastAPI

app = FastAPI()

@app.get("/users")
def get_user(name: str= None):# we can specify the type of user_id as int, if we pass a string it will give an error.
    return {"name": name}

# in url type ? after users 
# we can also specify default value for name parameter, if we do not pass any value for name it will return the default value.

# use url: http://127.0.0.1:8000/users?name=vinay