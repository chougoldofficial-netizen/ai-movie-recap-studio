import os
import tempfile
from pathlib import Path

import edge_tts
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from pydantic import BaseModel, Field

app = FastAPI(title="AI Movie Recap Studio - Myanmar Voice API", version="0.1.0")

# The frontend is hosted on GitHub Pages. Allow browser requests from it.
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["GET", "POST", "OPTIONS"],
    allow_headers=["*"],
)

class TTSRequest(BaseModel):
    text: str = Field(min_length=1, max_length=2500)
    voice: str = "my-MM-NilarNeural"
    rate: str = "+0%"

ALLOWED_VOICES = {"my-MM-NilarNeural", "my-MM-ThihaNeural"}

@app.get("/")
async def home():
    return {
        "service": "AI Movie Recap Studio Myanmar Voice API",
        "status": "ok",
        "voices": ["my-MM-NilarNeural", "my-MM-ThihaNeural"],
        "note": "Free-tier test backend; availability and rate limits depend on the upstream voice service and hosting provider.",
    }

@app.get("/health")
async def health():
    return {"ok": True}

@app.post("/tts")
async def create_tts(payload: TTSRequest):
    text = payload.text.strip()
    if not text:
        raise HTTPException(status_code=400, detail="Please enter Myanmar text.")
    if payload.voice not in ALLOWED_VOICES:
        raise HTTPException(status_code=400, detail="Unsupported voice. Choose Nilar or Thiha.")
    # Keep rate within a modest range to avoid malformed values.
    if payload.rate not in {"-10%", "-5%", "+0%", "+5%", "+10%"}:
        raise HTTPException(status_code=400, detail="Unsupported speech rate.")

    temp = tempfile.NamedTemporaryFile(delete=False, suffix=".mp3")
    temp_path = temp.name
    temp.close()
    try:
        communicate = edge_tts.Communicate(text, payload.voice, rate=payload.rate)
        await communicate.save(temp_path)
        if not Path(temp_path).exists() or Path(temp_path).stat().st_size == 0:
            raise RuntimeError("No audio was generated.")
        return FileResponse(
            temp_path,
            media_type="audio/mpeg",
            filename="myanmar-voice.mp3",
            background=None,
        )
    except Exception as exc:
        try:
            os.unlink(temp_path)
        except OSError:
            pass
        raise HTTPException(status_code=502, detail=f"Voice generation failed: {str(exc)[:250]}")

# Run command: uvicorn main:app --host 0.0.0.0 --port $PORT
