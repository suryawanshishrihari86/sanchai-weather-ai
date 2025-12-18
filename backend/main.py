from fastapi.middleware.cors import CORSMiddleware
from fastapi import FastAPI
from pydantic import BaseModel
from agent import get_agent

# Disable Swagger/OpenAPI completely (NOT required for assignment)
app = FastAPI(docs_url=None, redoc_url=None, openapi_url=None)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],   # allow frontend
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class UserQuery(BaseModel):
    message: str

@app.get("/")
def root():
    return {"status": "Backend is running"}

@app.post("/chat")
def chat(query: UserQuery):
    agent = get_agent()
    response = agent.run(query.message)
    return {"response": response}
