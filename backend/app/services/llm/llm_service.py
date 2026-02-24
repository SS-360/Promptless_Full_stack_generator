"""
Local LLM Service with support for:
- Ollama (easiest, recommended)
- Claude API (Anthropic)
- OpenAI GPT-4
- Google Gemini (FREE!)
"""

import os
import asyncio
from typing import Optional, Dict, Any
import httpx
from anthropic import Anthropic
from openai import OpenAI

from app.core.config import settings


class LocalLLMService:
    """Unified LLM service with local model support via Ollama"""
    
    def __init__(self, model: str = "qwen2.5-coder:14b"):
        self.model = model
        self.use_local = self._should_use_local(model)
        
        # Initialize clients
        self._init_clients()
        
        # Ollama configuration
        self.ollama_base_url = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434")
        
        # Gemini configuration
        from app.core.config import settings
        self.gemini_api_key = settings.gemini_api_key or os.getenv("GEMINI_API_KEY", "")
        
    def _should_use_local(self, model: str) -> bool:
        """Determine if this is a local Ollama model (not a cloud API model)."""
        # Cloud API prefixes — never route these to Ollama
        cloud_prefixes = ("gemini", "groq", "together", "huggingface", "claude", "gpt")
        if any(model.lower().startswith(p) for p in cloud_prefixes):
            return False
        # Everything else (qwen, llama, codellama, deepseek...) is Ollama
        local_models = ["qwen", "llama", "gemma", "mistral", "phi", "codellama", "deepseek", "tinyllama"]
        return any(name in model.lower() for name in local_models)
    
    def _init_clients(self):
        """Initialize API clients"""
        # Claude/Anthropic
        if settings.anthropic_api_key:
            try:
                self.anthropic = Anthropic(api_key=settings.anthropic_api_key)
            except Exception:
                self.anthropic = None
        else:
            self.anthropic = None
        
        # OpenAI
        if settings.openai_api_key:
            try:
                self.openai = OpenAI(api_key=settings.openai_api_key)
            except Exception:
                self.openai = None
        else:
            self.openai = None
    
    async def generate_text(self, prompt: str, max_tokens: int = 4000) -> str:
        """
        Generate text using configured model.
        Routes all cloud API models through ProductionLLMService with auto-fallback.
        Local/Ollama models handled directly via Ollama.
        """
        try:
            # Local Ollama models
            if self.use_local:
                return await self._generate_with_ollama(prompt, max_tokens)

            # All cloud API models -> ProductionLLMService (auto-fallback built in)
            from app.services.llm.production_llm_service import get_llm_service
            provider_map = {
                "gemini-1.5-flash":         "gemini",
                "gemini":                   "gemini",
                "groq-llama":               "groq",
                "groq":                     "groq",
                "together-qwen":            "together",
                "together":                 "together",
                "huggingface-mistral":      "huggingface",
                "huggingface":              "huggingface",
                "claude-sonnet-4-20250514": "claude",
                "claude":                   "claude",
                "gpt-4":                    "gpt4",
                "gpt4":                     "gpt4",
            }
            preferred = provider_map.get(self.model)
            svc = get_llm_service()
            import asyncio
            # Throttling is handled inside ProductionLLMService._throttle()
            return await svc.generate(prompt, max_tokens=max_tokens, preferred_provider=preferred)

        except Exception as e:
            print(f"LLM generation error: {e}")
            return await self._generate_mock(prompt)
    
    async def _generate_gemini(self, prompt: str, max_tokens: int) -> str:
        """Generate using Google Gemini (FREE!)"""
        try:
            async with httpx.AsyncClient(timeout=120.0) as client:
                response = await client.post(
                    f"https://generativelanguage.googleapis.com/v1beta/models/gemini-1.5-flash:generateContent?key={self.gemini_api_key}",
                    json={
                        "contents": [{
                            "parts": [{
                                "text": prompt
                            }]
                        }],
                        "generationConfig": {
                            "maxOutputTokens": max_tokens,
                            "temperature": 0.7,
                            "topP": 0.9,
                        }
                    }
                )
                
                if response.status_code == 200:
                    result = response.json()
                    return result["candidates"][0]["content"]["parts"][0]["text"]
                else:
                    print(f"Gemini error: {response.status_code} - {response.text}")
                    return await self._generate_mock(prompt)
                    
        except Exception as e:
            print(f"Gemini API error: {e}")
            return await self._generate_mock(prompt)
    
    async def _generate_with_ollama(self, prompt: str, max_tokens: int) -> str:
        """Generate using Ollama (local models)"""
        try:
            async with httpx.AsyncClient(timeout=300.0) as client:
                response = await client.post(
                    f"{self.ollama_base_url}/api/generate",
                    json={
                        "model": self.model,
                        "prompt": prompt,
                        "stream": False,
                        "options": {
                            "num_predict": max_tokens,
                            "temperature": 0.7,
                            "top_p": 0.9,
                        }
                    }
                )
                
                if response.status_code == 200:
                    result = response.json()
                    return result.get("response", "")
                else:
                    print(f"Ollama error: {response.status_code}")
                    return await self._generate_mock(prompt)
                    
        except Exception as e:
            print(f"Ollama connection error: {e}")
            print("Make sure Ollama is running: ollama serve")
            return await self._generate_mock(prompt)
    
    async def _generate_claude(self, prompt: str, max_tokens: int) -> str:
        """Generate using Claude"""
        message = self.anthropic.messages.create(
            model="claude-sonnet-4-20250514",
            max_tokens=max_tokens,
            messages=[
                {"role": "user", "content": prompt}
            ]
        )
        return message.content[0].text
    
    async def _generate_openai(self, prompt: str, max_tokens: int) -> str:
        """Generate using OpenAI"""
        response = self.openai.chat.completions.create(
            model="gpt-4",
            messages=[
                {"role": "user", "content": prompt}
            ],
            max_tokens=max_tokens
        )
        return response.choices[0].message.content
    
    async def _generate_mock(self, prompt: str) -> str:
        """
        Generate mock response (for testing without models)
        """
        if "analyze" in prompt.lower() or "intent" in prompt.lower():
            return """
            Intent Analysis:
            - Primary Goal: Create a modern, professional website
            - Target Audience: General consumers and businesses
            - Key Features: User-friendly navigation, responsive design, modern aesthetics
            - Style: Clean, professional, and contemporary
            - Complexity: Medium - suitable for small to medium businesses
            """
        
        elif "prompt" in prompt.lower() or "master" in prompt.lower():
            return """
            Master Generation Prompt:
            
            Create a complete, modern full-stack website with:
            - Professional, clean design with modern UI/UX principles
            - Responsive layout using Tailwind CSS for all screen sizes
            - Multiple pages with proper React Router navigation
            - Modern React components following best practices
            - FastAPI backend with RESTful API endpoints
            - Clean, production-ready code with proper error handling
            - TypeScript for type safety
            - Comprehensive documentation
            """
        
        elif "code" in prompt.lower() or "generate" in prompt.lower():
            return """
            {
                "status": "generated",
                "files_created": 25,
                "structure": "complete",
                "pages": ["Home", "About", "Services", "Contact"],
                "components": ["Header", "Footer", "Hero", "Card"],
                "backend_endpoints": ["/api/items", "/api/users"]
            }
            """
        
        return "Generated response based on the prompt."
    
    async def check_ollama_status(self) -> Dict[str, Any]:
        """Check if Ollama is running and which models are available"""
        try:
            async with httpx.AsyncClient(timeout=5.0) as client:
                # Check if Ollama is running
                response = await client.get(f"{self.ollama_base_url}/api/tags")
                
                if response.status_code == 200:
                    data = response.json()
                    models = [m["name"] for m in data.get("models", [])]
                    
                    return {
                        "running": True,
                        "available_models": models,
                        "has_qwen": any("qwen" in m.lower() for m in models),
                        "has_llama": any("llama" in m.lower() for m in models),
                        "has_gemma": any("gemma" in m.lower() for m in models),
                    }
                else:
                    return {"running": False, "error": f"Status: {response.status_code}"}
                    
        except Exception as e:
            return {
                "running": False,
                "error": str(e),
                "message": "Ollama not running. Start it with: ollama serve"
            }
    
    async def pull_model(self, model_name: str) -> Dict[str, Any]:
        """Pull a model from Ollama library"""
        try:
            async with httpx.AsyncClient(timeout=600.0) as client:
                response = await client.post(
                    f"{self.ollama_base_url}/api/pull",
                    json={"name": model_name},
                    timeout=600.0
                )
                
                if response.status_code == 200:
                    return {"success": True, "model": model_name}
                else:
                    return {"success": False, "error": f"Status: {response.status_code}"}
                    
        except Exception as e:
            return {"success": False, "error": str(e)}


# Model name mappings for easier selection
MODEL_MAPPINGS = {
    # Local models via Ollama
    "qwen2.5-coder": "qwen2.5-coder:14b",
    "qwen-coder": "qwen2.5-coder:14b",
    "qwen": "qwen2.5-coder:14b",
    
    "llama3.1": "llama3.1:8b",
    "llama3.1:8b": "llama3.1:8b",
    
    "llama3.2": "llama3.2:3b",
    "llama3.2:3b": "llama3.2:3b",
    "llama": "llama3.2:3b",
    
    "gemma2": "gemma2:9b",
    "gemma2:9b": "gemma2:9b",
    "gemma": "gemma2:9b",
    
    "codellama": "codellama:13b",
    "codellama:13b": "codellama:13b",
    
    "mistral": "mistral:7b",
    "phi3": "phi3:mini",
    
    # API models
    "claude": "claude-sonnet-4-20250514",
    "claude-sonnet-4-20250514": "claude-sonnet-4-20250514",
    "gpt4": "gpt-4",
    "gpt-4": "gpt-4",
}


def get_model_name(model_alias: str) -> str:
    """Get the actual model name from an alias"""
    return MODEL_MAPPINGS.get(model_alias.lower(), model_alias)
    
    async def _generate_with_ollama(self, prompt: str, max_tokens: int) -> str:
        """Generate using Ollama (local models)"""
        try:
            async with httpx.AsyncClient(timeout=300.0) as client:
                response = await client.post(
                    f"{self.ollama_base_url}/api/generate",
                    json={
                        "model": self.model,
                        "prompt": prompt,
                        "stream": False,
                        "options": {
                            "num_predict": max_tokens,
                            "temperature": 0.7,
                            "top_p": 0.9,
                        }
                    }
                )
                
                if response.status_code == 200:
                    result = response.json()
                    return result.get("response", "")
                else:
                    print(f"Ollama error: {response.status_code}")
                    return await self._generate_mock(prompt)
                    
        except Exception as e:
            print(f"Ollama connection error: {e}")
            print("Make sure Ollama is running: ollama serve")
            return await self._generate_mock(prompt)
    
    async def _generate_claude(self, prompt: str, max_tokens: int) -> str:
        """Generate using Claude"""
        message = self.anthropic.messages.create(
            model="claude-sonnet-4-20250514",
            max_tokens=max_tokens,
            messages=[
                {"role": "user", "content": prompt}
            ]
        )
        return message.content[0].text
    
    async def _generate_openai(self, prompt: str, max_tokens: int) -> str:
        """Generate using OpenAI"""
        response = self.openai.chat.completions.create(
            model="gpt-4",
            messages=[
                {"role": "user", "content": prompt}
            ],
            max_tokens=max_tokens
        )
        return response.choices[0].message.content
    
    async def _generate_mock(self, prompt: str) -> str:
        """Generate mock response (for testing without models)"""
        if "analyze" in prompt.lower() or "intent" in prompt.lower():
            return "Intent Analysis: Create a modern, professional website"
        elif "code" in prompt.lower() or "generate" in prompt.lower():
            return '{"status": "generated", "files_created": 25}'
        return "Generated response based on the prompt."

