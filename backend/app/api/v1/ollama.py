from fastapi import APIRouter, HTTPException
from typing import List, Dict, Any

from app.services.llm.llm_service import LocalLLMService

router = APIRouter()


@router.get("/ollama/status")
async def get_ollama_status():
    """
    Check if Ollama is running and which models are available
    """
    try:
        llm = LocalLLMService()
        status = await llm.check_ollama_status()
        return status
    except Exception as e:
        return {
            "running": False,
            "error": str(e),
            "message": "Failed to check Ollama status"
        }


@router.post("/ollama/pull/{model_name}")
async def pull_ollama_model(model_name: str):
    """
    Pull a model from Ollama library
    
    Examples:
    - qwen2.5-coder:14b
    - llama3.2:3b
    - gemma2:9b
    - codellama:13b
    """
    try:
        llm = LocalLLMService()
        result = await llm.pull_model(model_name)
        
        if result.get("success"):
            return {
                "status": "success",
                "message": f"Model {model_name} pulled successfully",
                "model": model_name
            }
        else:
            raise HTTPException(
                status_code=500,
                detail=result.get("error", "Failed to pull model")
            )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/ollama/models")
async def list_available_models():
    """
    List all available Ollama models
    """
    try:
        llm = LocalLLMService()
        status = await llm.check_ollama_status()
        
        if status.get("running"):
            return {
                "available_models": status.get("available_models", []),
                "recommended": [
                    {
                        "name": "qwen2.5-coder:14b",
                        "description": "Best for code generation",
                        "size": "~8GB",
                        "installed": status.get("has_qwen", False)
                    },
                    {
                        "name": "llama3.2:3b",
                        "description": "Fast and efficient",
                        "size": "~2GB",
                        "installed": status.get("has_llama", False)
                    },
                    {
                        "name": "gemma2:9b",
                        "description": "Balanced performance",
                        "size": "~5GB",
                        "installed": status.get("has_gemma", False)
                    },
                ]
            }
        else:
            raise HTTPException(
                status_code=503,
                detail="Ollama is not running. Start it with: ollama serve"
            )
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/models/info")
async def get_models_info():
    """
    Get information about all supported models (local and API)
    """
    return {
        "local_models": [
            {
                "id": "qwen2.5-coder:14b",
                "name": "Qwen 2.5 Coder 14B",
                "provider": "Ollama",
                "type": "local",
                "size": "~8GB",
                "description": "Specialized for code generation, best quality",
                "pull_command": "ollama pull qwen2.5-coder:14b"
            },
            {
                "id": "llama3.1:8b",
                "name": "Llama 3.1 8B",
                "provider": "Ollama",
                "type": "local",
                "size": "~5GB",
                "description": "Strong general purpose model, great for web development",
                "pull_command": "ollama pull llama3.1:8b"
            },
            {
                "id": "llama3.2:3b",
                "name": "Llama 3.2 3B",
                "provider": "Ollama",
                "type": "local",
                "size": "~2GB",
                "description": "Fast and efficient, good for quick iterations",
                "pull_command": "ollama pull llama3.2:3b"
            },
            {
                "id": "gemma2:9b",
                "name": "Gemma 2 9B",
                "provider": "Ollama",
                "type": "local",
                "size": "~5GB",
                "description": "Balanced between speed and quality",
                "pull_command": "ollama pull gemma2:9b"
            },
            {
                "id": "codellama:13b",
                "name": "Code Llama 13B",
                "provider": "Ollama",
                "type": "local",
                "size": "~7GB",
                "description": "Specialized for coding tasks",
                "pull_command": "ollama pull codellama:13b"
            },
        ],
        "api_models": [
            {
                "id": "claude",
                "name": "Claude Sonnet 4",
                "provider": "Anthropic",
                "type": "api",
                "description": "Most capable, requires API key",
                "cost": "$3 per million tokens"
            },
            {
                "id": "gpt4",
                "name": "GPT-4",
                "provider": "OpenAI",
                "type": "api",
                "description": "Creative and versatile, requires API key",
                "cost": "$30 per million tokens"
            },
        ]
    }
