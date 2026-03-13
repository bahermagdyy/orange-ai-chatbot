from fastapi import FastAPI
from pydantic import BaseModel
from chatbot import chat

app = FastAPI()

class Question(BaseModel):
    question: str

@app.post("/chat")
def chatbot_api(q: Question):

    answer = chat(q.question)

    return {
        "response": answer
    }
