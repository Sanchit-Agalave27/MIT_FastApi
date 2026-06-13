from fastapi import FastAPI

app = FastAPI()

@app.post("/create users")# cannot run post through browser, we have to use postman or any other api testing tool to test post method.
def Cretae_user(name: str, age: int, college: str, semester : int):# we can specify the type of user_id as int, if we pass a string it will give an error.
    return {
        "message": "User created successfully",
        "data":{
            "name": name,
            "age": age,
            "college": college,
            "semester": semester
        }
        
    }# output in postman is in JSON
