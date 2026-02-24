"""
Production-Grade Multi-API LLM Service
Supports multiple free and paid APIs with automatic fallback

FREE APIs (Priority order):
1. Google Gemini     - FREE, generous limits
2. Groq              - FREE, extremely fast
3. Together.ai       - $25 free credits
4. Hugging Face      - FREE inference API

Paid APIs:
5. Claude (Anthropic)
6. GPT-4 (OpenAI)

RATE LIMIT STRATEGY
-------------------
Instead of hammering an API until we get a 429 then waiting 60+ seconds,
we proactively wait a safe amount of time *before* every call.
Generation is slow-but-steady rather than fast-then-blocked.

Conservative intervals (well inside free-tier limits):
  Groq       : 30 req/min  ->  3 s between calls
  Gemini     : 15 req/min  ->  5 s between calls
  Together   : polite      ->  2 s between calls
  HuggingFace: varies      ->  3 s between calls
  Claude/GPT : paid        ->  1 s between calls
"""

import os
import time
import asyncio
import httpx
from typing import Optional, List

try:
    from anthropic import Anthropic
except ImportError:
    Anthropic = None

try:
    from openai import OpenAI
except ImportError:
    OpenAI = None


# Minimum seconds to wait between successive calls to the same provider
_PROVIDER_MIN_INTERVAL = {
    "groq":        3.0,
    "gemini":      5.0,
    "together":    2.0,
    "huggingface": 3.0,
    "claude":      1.0,
    "gpt4":        1.0,
}


class ProductionLLMService:
    """
    Production LLM service with multiple providers and automatic fallback.
    Priority: gemini -> groq -> together -> huggingface -> claude -> gpt4

    Proactive throttling: tracks the timestamp of the last call per provider
    and sleeps just long enough before the next call so we never hit a 429.
    """

    def __init__(self):
        from app.core.config import settings
        self.gemini_key      = settings.gemini_api_key      or os.getenv("GEMINI_API_KEY")
        self.groq_key        = settings.groq_api_key        or os.getenv("GROQ_API_KEY")
        self.together_key    = settings.together_api_key    or os.getenv("TOGETHER_API_KEY")
        self.huggingface_key = settings.huggingface_api_key or os.getenv("HUGGINGFACE_API_KEY")
        self.anthropic_key   = settings.anthropic_api_key   or os.getenv("ANTHROPIC_API_KEY")
        self.openai_key      = settings.openai_api_key      or os.getenv("OPENAI_API_KEY")

        self.anthropic_client = (
            Anthropic(api_key=self.anthropic_key)
            if self.anthropic_key and Anthropic else None
        )
        self.openai_client = (
            OpenAI(api_key=self.openai_key)
            if self.openai_key and OpenAI else None
        )

        self.available_providers = self._get_available_providers()
        # Tracks monotonic time of last call per provider
        self._last_call: dict = {}

        print("\n" + "=" * 70)
        print("🤖 PRODUCTION LLM SERVICE - INITIALIZED")
        print("=" * 70)
        print(f"Available providers: {', '.join(self.available_providers) or 'NONE - check .env!'}")
        print("Proactive throttling ON — steady generation, no rate-limit crashes.")
        print("=" * 70 + "\n")

    # ------------------------------------------------------------------
    # Helpers
    # ------------------------------------------------------------------

    def _get_available_providers(self) -> List[str]:
        providers = []
        if self.gemini_key:       providers.append("gemini")
        if self.groq_key:         providers.append("groq")
        if self.together_key:     providers.append("together")
        if self.huggingface_key:  providers.append("huggingface")
        if self.anthropic_client: providers.append("claude")
        if self.openai_client:    providers.append("gpt4")
        return providers

    async def _throttle(self, provider: str) -> None:
        """Sleep just long enough to stay inside the provider's rate limit."""
        min_interval = _PROVIDER_MIN_INTERVAL.get(provider, 2.0)
        last = self._last_call.get(provider, 0.0)
        elapsed = time.monotonic() - last
        wait = min_interval - elapsed
        if wait > 0:
            print(f"⏳ [{provider}] Pacing next call — waiting {wait:.1f}s...")
            await asyncio.sleep(wait)
        self._last_call[provider] = time.monotonic()

    # ------------------------------------------------------------------
    # Public API
    # ------------------------------------------------------------------

    async def generate(
        self,
        prompt: str,
        max_tokens: int = 4000,
        preferred_provider: Optional[str] = None,
    ) -> str:
        # Try preferred provider first
        if preferred_provider and preferred_provider in self.available_providers:
            try:
                await self._throttle(preferred_provider)
                result = await self._generate_with_provider(preferred_provider, prompt, max_tokens)
                print(f"✅ Used preferred provider: {preferred_provider}")
                return result
            except Exception as e:
                print(f"⚠️  {preferred_provider} failed: {e}")

        # Fall back through remaining providers
        for provider in self.available_providers:
            if provider == preferred_provider:
                continue
            try:
                print(f"🔄 Trying {provider}...")
                await self._throttle(provider)
                result = await self._generate_with_provider(provider, prompt, max_tokens)
                print(f"✅ Success with {provider}")
                return result
            except Exception as e:
                print(f"⚠️  {provider} failed: {e}")
                continue

        raise Exception("All LLM providers failed. Please check your API keys in backend/.env")

    async def _generate_with_provider(self, provider: str, prompt: str, max_tokens: int) -> str:
        if provider == "gemini":        return await self._generate_gemini(prompt, max_tokens)
        elif provider == "groq":        return await self._generate_groq(prompt, max_tokens)
        elif provider == "together":    return await self._generate_together(prompt, max_tokens)
        elif provider == "huggingface": return await self._generate_huggingface(prompt, max_tokens)
        elif provider == "claude":      return await self._generate_claude(prompt, max_tokens)
        elif provider == "gpt4":        return await self._generate_gpt4(prompt, max_tokens)
        else: raise Exception(f"Unknown provider: {provider}")

    # ------------------------------------------------------------------
    # Provider implementations
    # ------------------------------------------------------------------

    async def _generate_gemini(self, prompt: str, max_tokens: int) -> str:
        """Google Gemini - FREE, generous quota."""
        async with httpx.AsyncClient(timeout=120.0) as client:
            response = await client.post(
                f"https://generativelanguage.googleapis.com/v1beta/models/gemini-2.0-flash-lite:generateContent?key={self.gemini_key}",
                json={
                    "contents": [{"parts": [{"text": prompt}]}],
                    "generationConfig": {"maxOutputTokens": max_tokens, "temperature": 0.7, "topP": 0.9},
                },
            )
            if response.status_code == 200:
                result = response.json()
                return result["candidates"][0]["content"]["parts"][0]["text"]
            raise Exception(f"Gemini error {response.status_code}: {response.text[:200]}")

    async def _generate_groq(self, prompt: str, max_tokens: int) -> str:
        """
        Groq - FREE, very fast.
        _throttle() keeps us inside the rate limit proactively.
        One extra wait kept as a last-resort safety net.
        """
        async with httpx.AsyncClient(timeout=60.0) as client:
            response = await client.post(
                "https://api.groq.com/openai/v1/chat/completions",
                headers={"Authorization": f"Bearer {self.groq_key}", "Content-Type": "application/json"},
                json={
                    "model": "llama-3.3-70b-versatile",
                    "messages": [{"role": "user", "content": prompt}],
                    "max_tokens": min(max_tokens, 8000),
                    "temperature": 0.7,
                },
            )
            if response.status_code == 200:
                return response.json()["choices"][0]["message"]["content"]
            elif response.status_code == 429:
                # Proactive throttle wasn't enough — wait a full minute and retry once
                print("⏳ Groq still rate-limited — waiting 65s then retrying once...")
                await asyncio.sleep(65)
                self._last_call["groq"] = time.monotonic()
                return await self._generate_groq(prompt, max_tokens)
            raise Exception(f"Groq error {response.status_code}: {response.text[:200]}")

    async def _generate_together(self, prompt: str, max_tokens: int) -> str:
        """Together.ai - $25 free credits, good open-source code models."""
        async with httpx.AsyncClient(timeout=180.0) as client:
            response = await client.post(
                "https://api.together.xyz/v1/chat/completions",
                headers={"Authorization": f"Bearer {self.together_key}", "Content-Type": "application/json"},
                json={
                    "model": "Qwen/Qwen2.5-Coder-32B-Instruct",
                    "messages": [{"role": "user", "content": prompt}],
                    "max_tokens": max_tokens,
                    "temperature": 0.7,
                },
            )
            if response.status_code == 200:
                return response.json()["choices"][0]["message"]["content"]
            raise Exception(f"Together.ai error {response.status_code}: {response.text[:200]}")

    async def _generate_huggingface(self, prompt: str, max_tokens: int) -> str:
        """Hugging Face - uses Novita provider."""
        model_id = "meta-llama/Llama-3.1-8B-Instruct"
        async with httpx.AsyncClient(timeout=120.0) as client:
            response = await client.post(
                "https://router.huggingface.co/novita/v3/openai/chat/completions",
                headers={"Authorization": f"Bearer {self.huggingface_key}", "Content-Type": "application/json"},
                json={
                    "model": model_id,
                    "messages": [{"role": "user", "content": prompt}],
                    "max_tokens": min(max_tokens, 2048),
                    "temperature": 0.7,
                },
            )
            if response.status_code == 200:
                return response.json()["choices"][0]["message"]["content"]
            raise Exception(f"HuggingFace error {response.status_code}: {response.text[:200]}")

    async def _generate_claude(self, prompt: str, max_tokens: int) -> str:
        """Claude (Anthropic) - Paid, highest quality."""
        message = self.anthropic_client.messages.create(
            model="claude-sonnet-4-20250514",
            max_tokens=max_tokens,
            messages=[{"role": "user", "content": prompt}],
        )
        return message.content[0].text

    async def _generate_gpt4(self, prompt: str, max_tokens: int) -> str:
        """GPT-4 (OpenAI) - Paid."""
        response = self.openai_client.chat.completions.create(
            model="gpt-4",
            messages=[{"role": "user", "content": prompt}],
            max_tokens=max_tokens,
        )
        return response.choices[0].message.content

    def get_provider_for_model(self, model_value: str) -> Optional[str]:
        """Map UI model value to provider name."""
        mapping = {
            "gemini-1.5-flash":         "gemini",
            "gemini":                   "gemini",
            "groq-llama":               "groq",
            "groq":                     "groq",
            "together-qwen":            "together",
            "together":                 "together",
            "huggingface-mistral":      "huggingface",
            "huggingface":              "huggingface",
            "claude-sonnet-4-20250514": "claude",
            "gpt-4":                    "gpt4",
        }
        return mapping.get(model_value)


_llm_service: Optional[ProductionLLMService] = None


def get_llm_service() -> ProductionLLMService:
    global _llm_service
    if _llm_service is None:
        _llm_service = ProductionLLMService()
    return _llm_service
