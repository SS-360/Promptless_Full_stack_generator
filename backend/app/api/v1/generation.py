from fastapi import APIRouter, UploadFile, File, Form, HTTPException, BackgroundTasks
from fastapi.responses import FileResponse
from typing import List, Optional
import json
import uuid
from pathlib import Path
import asyncio
import logging

from app.schemas.generation import (
    GenerationResponse,
    GenerationStatusResponse,
    GenerationStatus
)
from app.services.generation.ai_website_generator import AIWebsiteGenerator
from app.services.persistent_store import persistent_store
from app.core.config import settings

# Setup logging
logger = logging.getLogger(__name__)

router = APIRouter()

# In-memory storage for generation status (faster access)
# Falls back to persistent store for survival across restarts
generation_store: dict = {}


def _get_generation(generation_id: str) -> Optional[dict]:
    """Get generation from memory or persistent store"""
    # Try memory first
    if generation_id in generation_store:
        return generation_store[generation_id]
    
    # Fall back to persistent store
    data = persistent_store.get(generation_id)
    if data:
        # Load into memory for faster access
        generation_store[generation_id] = data
        logger.info(f"Loaded generation {generation_id} from persistent store")
    return data


def _save_generation(generation_id: str, data: dict):
    """Save generation to both memory and persistent store"""
    generation_store[generation_id] = data
    persistent_store.set(generation_id, data)


def _delete_generation(generation_id: str):
    """Delete generation from both memory and persistent store"""
    if generation_id in generation_store:
        del generation_store[generation_id]
    persistent_store.delete(generation_id)


async def run_generation_task(
    generation_id: str,
    website_type: str,
    selected_words: List[str],
    expectations: str,
    model: Optional[str],
    uploaded_files: List[UploadFile],
    user_answers: Optional[dict] = None,
    force_template: bool = False,
):
    """Background task to run website generation"""
    try:
        # Update status
        data = _get_generation(generation_id)
        if data:
            data["status"] = GenerationStatus.PROCESSING
            data["progress"] = 10
            data["current_step"] = "Using template..." if force_template else "Initializing generation..."
            _save_generation(generation_id, data)
        
        # Create generator
        generator = AIWebsiteGenerator(generation_id)
        
        # Update progress
        generation_store[generation_id]["progress"] = 20
        generation_store[generation_id]["current_step"] = "Applying template..." if force_template else "Analyzing requirements..."
        _save_generation(generation_id, generation_store[generation_id])
        
        # Generate website
        result = await generator.generate(
            website_type=website_type,
            selected_words=selected_words,
            expectations=expectations,
            model=model or settings.default_model,
            uploaded_files=uploaded_files,
            user_answers=user_answers or {},
            force_template=force_template,
        )
        
        # Update status - completed
        generation_store[generation_id]["status"] = GenerationStatus.COMPLETED
        generation_store[generation_id]["progress"] = 100
        generation_store[generation_id]["current_step"] = "Generation completed!"
        generation_store[generation_id]["files_created"] = result.get("files_created", 0)
        generation_store[generation_id]["output_path"] = result.get("output_path", "")
        _save_generation(generation_id, generation_store[generation_id])
        
    except Exception as e:
        # Update status - failed
        generation_store[generation_id]["status"] = GenerationStatus.FAILED
        generation_store[generation_id]["error_message"] = str(e)
        generation_store[generation_id]["current_step"] = "Generation failed"
        _save_generation(generation_id, generation_store[generation_id])
        print(f"Generation error: {e}")


@router.post("/generate/start", response_model=GenerationResponse)
async def start_generation(
    background_tasks: BackgroundTasks,
    website_type: str = Form(...),
    selected_words: str = Form(...),  # JSON string
    expectations: str = Form(""),
    model: Optional[str] = Form(None),
    files: List[UploadFile] = File(default=[]),
    user_answers: Optional[str] = Form("{}"),  # JSON string
    force_template: bool = Form(False),
):
    """
    Start a new website generation

    - **website_type**: Type of website (e-commerce, blog, portfolio, saas, restaurant, corporate, agency, landing)
    - **selected_words**: JSON array of selected feature words
    - **expectations**: User's expectations and requirements
    - **model**: Optional LLM model override
    - **files**: Optional uploaded files (logo, content, etc.)
    - **force_template**: Skip the LLM entirely and use the hardcoded template directly
    """
    try:
        # Parse selected words
        words_list = json.loads(selected_words) if selected_words else []
        
        # Parse user answers from QuestionCard
        answers_dict = json.loads(user_answers) if user_answers else {}
        
        # Generate unique ID
        generation_id = f"gen_{uuid.uuid4().hex[:12]}"
        logger.info(f"Starting generation with ID: {generation_id}")
        logger.info(f"Website type: {website_type}, Features: {words_list}, Model: {model}, force_template: {force_template}")
        
        # Initialize generation status
        generation_store[generation_id] = {
            "generation_id": generation_id,
            "status": GenerationStatus.PENDING,
            "progress": 0,
            "current_step": "Queued",
            "files_created": 0,
            "estimated_remaining": 30 if force_template else 180,
            "error_message": None,
            "output_path": None,
            "source": "template" if force_template else "ai",
        }
        
        logger.info(f"Generation {generation_id} added to store. Store size: {len(generation_store)}")
        
        # Save to persistent store
        _save_generation(generation_id, generation_store[generation_id])
        
        # Start background task
        background_tasks.add_task(
            run_generation_task,
            generation_id,
            website_type,
            words_list,
            expectations,
            model,
            files,
            answers_dict,
            force_template,
        )
        
        return GenerationResponse(
            generation_id=generation_id,
            status=GenerationStatus.PENDING,
            estimated_time_seconds=30 if force_template else 180,
            message="Using hardcoded template — should be ready in ~30s" if force_template else "Generation started successfully"
        )
        
    except Exception as e:
        logger.error(f"Failed to start generation: {e}", exc_info=True)
        raise HTTPException(status_code=500, detail=f"Failed to start generation: {str(e)}")


# NOTE: These static routes MUST be defined before /{generation_id} parameterized routes
# to prevent FastAPI from matching "list" or "debug" as a generation_id path parameter.

@router.get("/generate/list")
async def list_generations():
    """List all generations (from memory and persistent storage)"""
    # Get all from persistent store
    all_gens = persistent_store.list_all()
    
    # Merge with memory store (memory is more up-to-date)
    for gen_id, data in generation_store.items():
        all_gens[gen_id] = data
    
    return {
        "generations": [
            {
                "generation_id": gen_id,
                "status": data["status"],
                "progress": data["progress"]
            }
            for gen_id, data in all_gens.items()
        ],
        "total": len(all_gens),
        "in_memory": len(generation_store),
        "in_storage": len(persistent_store.list_all())
    }


@router.get("/generate/debug/store")
async def debug_store():
    """Debug endpoint to view generation store"""
    return {
        "memory_store": {
            "size": len(generation_store),
            "generations": generation_store
        },
        "persistent_store": {
            "size": len(persistent_store.list_all()),
            "generations": persistent_store.list_all()
        }
    }


@router.get("/generate/{generation_id}/status", response_model=GenerationStatusResponse)
async def get_generation_status(generation_id: str):
    """
    Get the status of a generation
    
    - **generation_id**: The ID returned from start_generation
    """
    logger.info(f"Status check for generation: {generation_id}")
    logger.info(f"Current store has {len(generation_store)} items: {list(generation_store.keys())}")
    
    # Try to get from memory or persistent store
    status_data = _get_generation(generation_id)
    
    if not status_data:
        logger.warning(f"Generation {generation_id} not found in store or persistent storage")
        raise HTTPException(status_code=404, detail="Generation not found")
    
    # Calculate remaining time
    progress = status_data["progress"]
    if progress > 0 and progress < 100:
        estimated_remaining = int(180 * (100 - progress) / 100)
    else:
        estimated_remaining = 0
    
    return GenerationStatusResponse(
        generation_id=generation_id,
        status=status_data["status"],
        progress=status_data["progress"],
        current_step=status_data["current_step"],
        files_created=status_data["files_created"],
        estimated_remaining=estimated_remaining,
        error_message=status_data.get("error_message")
    )


@router.get("/generate/{generation_id}/download")
async def download_generation(generation_id: str):
    """
    Download the generated website as a ZIP file
    
    - **generation_id**: The ID of the completed generation
    """
    status_data = _get_generation(generation_id)
    
    if not status_data:
        raise HTTPException(status_code=404, detail="Generation not found")
    
    if status_data["status"] != GenerationStatus.COMPLETED:
        raise HTTPException(status_code=400, detail="Generation not completed yet")
    
    output_path = status_data.get("output_path")
    if not output_path or not Path(output_path).exists():
        raise HTTPException(status_code=404, detail="Generated files not found")
    
    # Return ZIP file
    return FileResponse(
        path=output_path,
        media_type="application/zip",
        filename=f"{generation_id}.zip"
    )


@router.delete("/generate/{generation_id}")
async def delete_generation(generation_id: str):
    """
    Delete a generation and its files
    
    - **generation_id**: The ID of the generation to delete
    """
    status_data = _get_generation(generation_id)
    
    if not status_data:
        raise HTTPException(status_code=404, detail="Generation not found")
    
    # Remove from both stores
    _delete_generation(generation_id)
    
    # Delete files if they exist
    output_path = status_data.get("output_path")
    if output_path and Path(output_path).exists():
        try:
            Path(output_path).unlink()
        except Exception as e:
            print(f"Failed to delete file: {e}")
    
    return {"message": "Generation deleted successfully"}
