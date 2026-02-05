from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import google.generativeai as genai
from pydantic import BaseModel
from typing import List

app = FastAPI()

# عشان الموقع يقدر يكلم البوت بدون مشاكل
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# إعداد جيمناي بمفتاحك
genai.configure(api_key="AIzaSyCOs9KnUI1gEklxTIuWZyBhQ1lxmGAl6vI")
model = genai.GenerativeModel('gemini-1.5-flash')


class ChatRequest(BaseModel):
    message: str
    history: List[str]


@app.get("/")
def home():
    return {"message": "Server is running!"}


@app.post("/chat")
async def chat(request: ChatRequest):
    try:
        # هنا بنجمع آخر 5 رسائل عشان البوت يفتكر الكلام
        context = "\n".join(request.history[-5:])
        full_prompt = f"Previous Conversation:\n{context}\n\nUser: {request.message}\nAI:"

        response = model.generate_content(full_prompt)
        return {"reply": response.text}
    except Exception as e:
        return {"error": str(e)}