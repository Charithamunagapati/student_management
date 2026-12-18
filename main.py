from fastapi import FastAPI
app = FastAPI()

@app.get("/")
def get_students():
    return {"students":["ram","shyam","hari"]}


@app.post("/students")
def post_student():
    return{"message":"Student added successfully"}


@app.put("/students")
def put_student():
    return {"message":"Student updated successfully"}

@app.delete("/students")
def delete_student():
    return {"message":"Student deleted successfully"}

@app.delete("/students")
def delete_student():
    return {"message":"Student deleted successfully"}