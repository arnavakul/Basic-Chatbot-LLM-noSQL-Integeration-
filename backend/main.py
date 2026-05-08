from fastapi import FastAPI
from db import employees_collections
from chatbot import generate_query

app = FastAPI()

@app.get("/")
def home():
    return {"message":"Backend Running"}


from pydantic import BaseModel

class ChatRequest(BaseModel):
    message: str

@app.post("/chat")
def chat(request: ChatRequest):

    try:

        query = generate_query(request.message)

        employees = list(employees_collections.find(query))

        for employee in employees:
            employee["_id"] = str(employee["_id"])

        return {
            "query_generated": query,
            "results": employees
        }

    except Exception as e:

        return {
            "error": str(e)
        }

@app.get("/employees")
def get_employees():
    employees = list(employees_collections.find({}))
    
    for employee in employees:
        employee["_id"] = str(employee["_id"])
    
    return {
        "employees": employees
    }     