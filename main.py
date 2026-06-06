from fastapi import FastAPI
from database import get_connection
from datetime import date

app = FastAPI()

# Test route - check if API is working
@app.get("/")
def home():
    return {"message": "Task Management API is running!"}


#Create a new task
@app.post("/tasks")
def create_task(title:str, description:str):
    conn = get_connection()
    cursor = conn.cursor()
    
    cursor.execute(
        "INSERT INTO tasks(title, description, status,created_date) VALUES(%s, %s, %s,%s)",
        (title,description,'pending',date.today())
    )
    
    conn.commit()
    cursor.close()
    conn.close()
    
    return {"message":"Task created successfully!"}


#Get all task
@app.get("/tasks")
def get_tasks():
    conn = get_connection()
    cursor = conn.cursor()
    
    cursor.execute("SELECT * FROM tasks")
    tasks = cursor.fetchall()
    
    cursor.close()
    conn.close()
    return {"tasks": tasks}


#get single task by ID
@app.get("/tasks/{task_id}")
def get_task(task_id: int):
    conn = get_connection()
    cursor = conn.cursor()
    
    cursor.execute("SELECT * FROM tasks WHERE task_id = %s",(task_id,))
    task = cursor.fetchone()
    
    cursor.close()
    conn.close()
    
    return{"task":task}

#put task
@app.put("/tasks/{task_id}")
def update_task(task_id: int, status: str):
    conn = get_connection()
    cursor = conn.cursor()
    
    cursor.execute(
        "UPDATE tasks SET status = %s WHERE task_id = %s",(status,task_id)
    )
    
    conn.commit()
    cursor.close()
    conn.close()
    
    return{"message": "Task updated succesfully!"}

#Delete task
@app.delete("/tasks/{task_id}")
def delete_task(task_id: int):
    conn = get_connection()
    cursor = conn.cursor()
    
    cursor.execute(
        "DELETE FROM tasks WHERE task_id = %s",
        (task_id,)
    )
    
    conn.commit()
    cursor.close()
    conn.close()
    
    return{"message":"Your task deleted succesfully"}
    