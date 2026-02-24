from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import JSONResponse
import os
from pathlib import Path

from app.api.v1 import generation, wordpile, ollama, questions

app = FastAPI(
    title="Promptless Website Generator API",
    version="2.0.0",
    description="Generate complete full-stack websites without writing prompts"
)

# CORS middleware - Allow all origins for development
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, specify your frontend URL
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(generation.router, prefix="/api/v1", tags=["generation"])
app.include_router(wordpile.router, prefix="/api/v1", tags=["wordpile"])
app.include_router(ollama.router, prefix="/api/v1", tags=["ollama"])
app.include_router(questions.router, prefix="/api/v1", tags=["questions"])

# Create output directory if it doesn't exist
output_dir = Path(__file__).parent.parent / "generated_sites"
output_dir.mkdir(exist_ok=True)

# Serve generated sites for download
try:
    app.mount("/generated", StaticFiles(directory=str(output_dir)), name="generated")
except Exception:
    pass  # Directory might be empty on first run


@app.get("/")
async def root():
    """Root endpoint"""
    return {
        "message": "Promptless Website Generator API",
        "version": "2.0.0",
        "status": "running",
        "docs": "/docs",
        "api": "/api/v1"
    }


@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "api_version": "2.0.0"
    }


@app.exception_handler(Exception)
async def global_exception_handler(request, exc):
    """Global exception handler"""
    return JSONResponse(
        status_code=500,
        content={
            "error": "Internal server error",
            "detail": str(exc),
            "type": type(exc).__name__
        }
    )
