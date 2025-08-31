from fastapi import FastAPI
from pydantic import BaseModel
from services.llm import ask_llm
from fastapi.responses import PlainTextResponse


# Define the FastAPI application
app = FastAPI(title="Dentist Bot API", version="0.1")

# Define request body schema
class ChatRequest(BaseModel):
    message: str

# Define response schema
class ChatResponse(BaseModel):
    reply: str

@app.get("/")
def root():
    """Health check endpoint"""
    return {"status": "ok", "message": "Dentist Bot API is running"}

@app.post("/chat", response_model=ChatResponse)
def chat(req: ChatRequest):
    """
    Endpoint that receives a user message and returns the bot's reply.
    """
    reply = ask_llm(req.message)
    return ChatResponse(reply=reply)

from fastapi import Request

@app.post("/whatsapp/webhook")
async def whatsapp_webhook(request: Request):
    data = await request.form()
    message = data.get("Body", "")
    sender = data.get("From", "")

    reply = f"Hi {sender}, you said: {message}"

    return PlainTextResponse(f"<Response><Message>{reply}</Message></Response>", media_type="application/xml")
