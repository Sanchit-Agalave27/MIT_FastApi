
# get method is used to fetch data from the database 
# post method is used to insert data into the database.
# put method is used to update data in the database/update data completely.
# patch method is used to update data in the database/update data partially.
# delete method is used to delete data from the database.

from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Welcome FastAPI"}

@app.get("/about")
def about():
    return {"message": "This is ecommerce"}

@app.get("/contact")
def contact():
    return {"contact": "Contact us on linkedin"}

@app.get("/privacy")
def privacy():
    return {"privacy": "copyright"}

@app.get("/products")
def products():
    return {"Products": "Biscuits, Chocolates"}

# user/1 this is dynamic url
