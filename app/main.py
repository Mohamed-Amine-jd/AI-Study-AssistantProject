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
    
    
    
class QuizRequest(BaseModel):
    topic: str= Field(
        ...,
        min_length=2,
        max_length=100,
    )  
    
    num_questions: int= Field(
        
        default=3,
        ge=1,
        le=10
    )
    
    
class SummariseRequest(BaseModel):
    text: str= Field(
        ...,
        min_length=10,
        max_length=5000,
    )
    
    max_bullets: int= Field(
        default=3,
        ge=1,
        le=5
    )
    
    
@app.post("/summarise")
def summarise(request:SummariseRequest):
    
    words=request.text.split() 
    return {
        "Summary":[
            "This is a placeholder summary.","the real Ai summary will be connected later","This is a placeholder summary.","the real Ai summary will be connected later","This is a placeholder summary.","the real Ai summary will be connected later","This is a placeholder summary.","the real Ai summary will be connected later","This is a placeholder summary.","the real Ai summary will be connected later"
                ][:request.max_bullets],
        "word_count":len(words),
        "mode":"placeholder"
    }
    
   
@app.post("/chat", response_model=ChatResponse)
def chat(request:ChatRequest):
    
    cleaned_message = request.message.strip()
    if not cleaned_message:
        raise HTTPException(status_code=400, detail="Message cannot be empty or whitespace.")
    return{
        
        "answer": f"You said: {cleaned_message}",
        "mode":"placeholder" 
        
        
    }
    
@app.post("/quiz")
def generate_quiz(request:QuizRequest):
    
    questions = []
    
    for i in range(1, request.num_questions + 1):
        
        questions.append({
            "question": f" question {i} about {request.topic}",
            "options": ["Option A", "Option B", "Option C", "Option D"],
            "answer": "Option A"
        })
        
    return {
        "topic": request.topic,
        "num_questions": request.num_questions,
        "questions": questions,
        "mode": "placeholder"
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