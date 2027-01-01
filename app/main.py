from fastapi import FastAPI
from pydantic import BaseModel,Field
from fastapi import HTTPException



app=FastAPI(
    title="AI Study Assistant",
    description="A simple API for the AI Study Assistant"
    )

class ChatRequest(BaseModel):
    message: str= Field(
        ...,
        min_length=1,
        max_length=2000,
    )
class ChatResponse(BaseModel):
    answer: str
    mode: str
    
   
@app.post("/chat", response_model=ChatResponse)
def chat(request:ChatRequest):
    return{
        
        "answer": f"You said: {request.message}",
        "mode":"placeholder" 
        
        
    }
 
 #This is a simple chat endpoint that takes a message and returns an answer.


@app.get("/")
def root():
    return {
        
        "message": "Hello, welcome to the AI Study Assistant!"
        
        }
    
    
@app.get("/health")
def health():
    return{
        "status":"ok",
        "message":"Backend is running!!"
    }
    
@app.get("/about")
def about():
    return{
        "project":"AI study assistant",
        "Developer":"Student x",
        "purpose":"Help students revise lessons"
    }