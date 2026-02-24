from pydantic_settings import BaseSettings
from typing import Optional
import os
from pathlib import Path

# Always resolve .env relative to THIS file (backend/app/core/config.py)
# so it works no matter where you launch uvicorn from
_ENV_FILE = Path(__file__).parent.parent.parent / ".env"


class Settings(BaseSettings):
    """Application settings"""

    # API Keys - Free Tier
    gemini_api_key: Optional[str] = None
    groq_api_key: Optional[str] = None
    together_api_key: Optional[str] = None
    huggingface_api_key: Optional[str] = None

    # API Keys - Paid Tier
    anthropic_api_key: Optional[str] = None
    openai_api_key: Optional[str] = None

    # LLM Settings
    ollama_base_url: str = "http://localhost:11434"

    # Default model
    default_model: str = "gemini-1.5-flash"

    # Server settings
    host: str = "127.0.0.1"
    port: int = 8000

    # Generation settings
    max_pages: int = 15
    generation_timeout: int = 600
    output_dir: str = "../generated_sites"

    # Paths
    base_dir: Path = Path(__file__).parent.parent.parent
    templates_dir: Path = Path(__file__).parent.parent / "templates"

    class Config:
        env_file = str(_ENV_FILE)       # absolute path - always works
        env_file_encoding = "utf-8"
        case_sensitive = False


# Global settings instance
settings = Settings()

# Debug: print which keys were loaded (masks the actual values)
print("\n" + "="*60)
print("📋 ENV FILE:", _ENV_FILE)
print("📋 ENV FILE EXISTS:", _ENV_FILE.exists())
print("🔑 Keys loaded:")
print(f"   GEMINI:      {'✅ set' if settings.gemini_api_key else '❌ missing'}")
print(f"   GROQ:        {'✅ set' if settings.groq_api_key else '❌ missing'}")
print(f"   TOGETHER:    {'✅ set' if settings.together_api_key else '❌ missing'}")
print(f"   HUGGINGFACE: {'✅ set' if settings.huggingface_api_key else '❌ missing'}")
print("="*60 + "\n")

# Ensure output directory exists
output_path = Path(settings.base_dir) / settings.output_dir
output_path.mkdir(parents=True, exist_ok=True)
settings.output_dir = str(output_path)
