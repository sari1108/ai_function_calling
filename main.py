from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
from openai_service import openai_chat_completion  # Agent שלנו

app = FastAPI(title="Task Manager Chat API")

# 1. הגדרת CORS (חובה לבונוס של ה-React)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 2. מודל בקשה
class MessageRequest(BaseModel):
    message: str

# 3. דף הבית
@app.get("/")
async def root():
    return {"message": "Welcome to Task Manager Chat API"}

# 4. נקודת POST ל-Agent (שימי לב שזה מופיע אחרי הגדרת ה-app)
@app.post("/chat")
async def chat(request: MessageRequest):
    response = await openai_chat_completion(request.message)
    if response is None:
        return {"error": "Something went wrong with the API"}
    return {"response": response}