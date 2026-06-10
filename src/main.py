from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class ChatRequest(BaseModel):
    prompt: str


class ChatResponse(BaseModel):
    response: str

@app.get("/")
def read_root():
    return {"Hello": "World"}


@app.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest):
    return ChatResponse(response=f"You said: {request.prompt}")

@app.get("/health")
def health():
    return {"status": "ok"}