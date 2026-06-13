from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

# Our live, in-memory array database
todos = []

# 2. Fixed 'title' to str and 'completed' spelling
class Todo(BaseModel):
    id: int
    title: str       
    completed: bool  

# --- CREATE (POST) ---
@app.post("/todo")
def create_todo(todo: Todo):
    # Fixed the spacing/indentation here
    todos.append(todo.dict())
    return {"message": "Todo added successfully!", "data": todo}

# --- SHOW ALL (GET) ---
@app.get("/todos")
def get_all_todos():
    return todos

# --- SHOW SINGLE (GET BY ID) ---
@app.get("/todos/{todo_id}")
def get_todo(todo_id: int):
    for todo in todos:
        if todo["id"] == todo_id:
            return todo
    raise HTTPException(status_code=404, detail="Todo not found")

# --- UPDATE (PUT) ---
@app.put("/todos/{todo_id}")
def update_todo(todo_id: int, updated_todo: Todo):
    for index, todo in enumerate(todos):
        if todo["id"] == todo_id:
            todos[index] = updated_todo.dict()
            return {"message": "Todo updated successfully", "data": todos[index]}
            
    raise HTTPException(status_code=404, detail="Todo not found")

# --- DELETE (DELETE) ---
@app.delete("/todos/{todo_id}")
def delete_todo(todo_id: int):
    for index, todo in enumerate(todos):
        if todo["id"] == todo_id:
            deleted_item = todos.pop(index)
            return {"message": "Todo deleted successfully", "data": deleted_item}
            
    raise HTTPException(status_code=404, detail="Todo not found")