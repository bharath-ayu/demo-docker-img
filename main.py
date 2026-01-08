from fastapi import FastAPI
from pydantic import BaseModel
from datetime import datetime

app = FastAPI(title="Cloud Run Backend")

class EchoRequest(BaseModel):
    message: str
    data: dict = {}

@app.get("/")
async def root():
    return {
        "message": "Hello from Cloud Run!",
        "timestamp": datetime.now().isoformat(),
        "framework": "FastAPI"
    }

@app.get("/health")
async def health():
    return {"status": "healthy"}

@app.post("/api/echo")
async def echo(request: EchoRequest):
    return {
        "received": request.dict(),
        "message": "Echo successful"
    }

@app.get("/api/info")
async def info():
    return {
        "version": "1.0.0",
        "endpoints": ["/", "/health", "/api/echo", "/api/info"]
    }
