
from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pathlib import Path

app = FastAPI(title="VoiceClone AI")

BASE = Path(__file__).parent

@app.get("/")
def home():
    return FileResponse(BASE / "index.html")

@app.get("/health")
def health():
    return {"status": "online"}

@app.get("/api/status")
def api_status():
    return {
        "website": "online",
        "voice_cloning": "not_connected",
        "languages": ["Urdu", "English"]
    }
