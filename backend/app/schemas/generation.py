from pydantic import BaseModel, Field
from typing import List, Optional, Dict, Any
from enum import Enum


class WebsiteType(str, Enum):
    """Available website types"""
    ECOMMERCE = "e-commerce"
    BLOG = "blog"
    PORTFOLIO = "portfolio"
    SAAS = "saas"
    RESTAURANT = "restaurant"
    CORPORATE = "corporate"
    AGENCY = "agency"
    LANDING = "landing"


class GenerationStatus(str, Enum):
    """Generation status enum"""
    PENDING = "pending"
    PROCESSING = "processing"
    COMPLETED = "completed"
    FAILED = "failed"


class GenerationRequest(BaseModel):
    """Request model for website generation"""
    website_type: str = Field(..., description="Type of website to generate")
    selected_words: List[str] = Field(default_factory=list, description="Selected feature words")
    expectations: str = Field(default="", description="User's expectations and requirements")
    model: Optional[str] = Field(None, description="LLM model to use")
    db_schema: Optional[Dict[str, Any]] = Field(None, description="Optional database schema")


class GenerationResponse(BaseModel):
    """Response model for generation start"""
    generation_id: str
    status: GenerationStatus
    estimated_time_seconds: int = 180
    message: str = "Generation started successfully"


class GenerationStatusResponse(BaseModel):
    """Response model for generation status check"""
    generation_id: str
    status: GenerationStatus
    progress: int = Field(ge=0, le=100, description="Progress percentage")
    current_step: str = ""
    files_created: int = 0
    estimated_remaining: int = 0
    error_message: Optional[str] = None


class WordPileRequest(BaseModel):
    """Request model for word pile generation"""
    website_type: str
    previous_selections: List[str] = Field(default_factory=list)
    selected_word: Optional[str] = None


class WordPileResponse(BaseModel):
    """Response model for word pile"""
    words: List[str]
    context: str = ""
    related_to: Optional[str] = None
