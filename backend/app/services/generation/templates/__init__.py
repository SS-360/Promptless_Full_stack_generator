"""
Hardcoded Template Engine for Promptless S-CLASS
================================================
8 unique, production-ready full-stack templates.
Used as fallback when LLM generation fails or produces incomplete code.
Templates are customized with user inputs (site name, features, colors, etc.)
"""

from .template_engine import TemplateEngine, get_template_for_type

__all__ = ["TemplateEngine", "get_template_for_type"]
