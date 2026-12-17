
import io
import logging

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import StreamingResponse
from pydantic import BaseModel

from .tts import generate_wav_bytes


# Logging configuration
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


# Create FastAPI application
app = FastAPI(
    title="Khmer Spark-TTS API",
    description="Local Khmer Text-to-Speech Application",
    version="1.0.0"
)


# CORS configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Request model
class TTSRequest(BaseModel):
    text: str


# Home endpoint
@app.get("/")
def home():
    return {
        "message": "Khmer Spark-TTS API is running!",
        "status": "ready"
    }


# Health check endpoint
@app.get("/health")
def health():
    return {"status": "healthy"}


# Text-to-Speech endpoint
@app.post("/tts")
def text_to_speech(request: TTSRequest):

    if not request.text.strip():
        raise HTTPException(
            status_code=400,
            detail="Text cannot be empty"
        )

    try:
        logger.info("Starting Khmer speech generation...")

        audio = generate_wav_bytes(request.text.strip())

        logger.info("Khmer speech generated successfully.")

        return StreamingResponse(
            io.BytesIO(audio),
            media_type="audio/wav",
            headers={
                "Content-Disposition":
                'attachment; filename="khmer-voice.wav"'
            }
        )

    except Exception as e:
        logger.exception("TTS generation failed")

        raise HTTPException(
            status_code=500,
            detail=f"TTS generation failed: {str(e)}"
        )
