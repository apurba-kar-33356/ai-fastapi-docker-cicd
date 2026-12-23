
import os
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

app = FastAPI(title="AI Question Answering Application")

api_key = os.getenv("OPENAI_API_KEY")
client = OpenAI(api_key=api_key) if api_key else None

class Question(BaseModel):
    question: str

@app.get("/")
def home():
    return {"message": "AI Application is running"}

@app.post("/ask")
def ask_question(data: Question):
    if client is None:
        raise HTTPException(
            status_code=503,
            detail="OPENAI_API_KEY is not configured",
        )

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {
                "role": "user",
                "content": data.question
            }
        ]
    )

    return {
        "question": data.question,
        "answer": response.choices[0].message.content
    }
