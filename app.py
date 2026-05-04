from fastapi import FastAPI
from pydantic import BaseModel
from model import detect_emotion
from llm import generate_llm_response

app = FastAPI()

class UserInput(BaseModel):
    text: str

@app.get("/")
def home():
    return {"message": "server running"}

@app.post("/chat")
def chat(input: UserInput):
    emotion = detect_emotion(input.text)
    response = generate_llm_response(input.text, emotion)

    return {
        "emotion": emotion,
        "response": response
    }