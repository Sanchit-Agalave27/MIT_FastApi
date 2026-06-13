from fastapi import FastAPI

app = FastAPI()

@app.get("/items")
def get_items(name: str = None, price: int = 0):
    return {
        "name": name,
        "price": price
    }

# http://127.0.0.1:8000/items?name=vinay&price=100

