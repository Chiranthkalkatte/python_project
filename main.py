from fastapi import FastAPI


app = FastAPI()

@app.get("/items")
def root_read():
    return {"message":"Hello FAST api"}

@app.get("/items/{item_id}")
def read_item():
    return ({"item_id": "sugar", "q": 10})