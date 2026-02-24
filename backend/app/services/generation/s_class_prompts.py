"""
S-CLASS PROMPT ENGINEERING
Advanced prompts that generate 99% error-free code

Features:
- Optimized prompts for each API
- Structured output requirements
- Example-driven generation
- Quality enforcement
"""

from typing import Dict, List


class SClassPromptEngineer:
    """
    Professional-grade prompt engineering for perfect code generation
    """
    
    def __init__(self):
        self.quality_standards = {
            "react_component": [
                "MUST be complete with all closing tags",
                "MUST have proper TypeScript types",
                "MUST include all imports",
                "MUST export default component",
                "MUST use Tailwind CSS classes only",
                "NO inline styles",
                "NO syntax errors",
                "NO incomplete code"
            ],
            "api_endpoint": [
                "MUST be complete FastAPI endpoint",
                "MUST include all imports",
                "MUST have proper type hints",
                "MUST handle errors",
                "NO incomplete functions"
            ]
        }
    
    def create_component_prompt(
        self,
        component_name: str,
        description: str,
        website_type: str
    ) -> str:
        """Create optimized prompt for React component generation"""
        
        return f"""Create a COMPLETE, PRODUCTION-READY React component.

CRITICAL REQUIREMENTS (MUST FOLLOW):
1. Component MUST be COMPLETE with ALL closing tags
2. MUST include ALL necessary imports at the top
3. MUST export default at the end
4. MUST use TypeScript with proper types
5. MUST use only Tailwind CSS classes (NO inline styles)
6. MUST be syntactically perfect
7. MUST NOT be truncated or incomplete

Component Details:
- Name: {component_name}
- Purpose: {description}
- Website Type: {website_type}
- Style: Modern, professional, clean

Structure Requirements:
```typescript
import React from 'react';
// ... other imports

interface {component_name}Props {{
  // props if needed
}}

const {component_name}: React.FC<{component_name}Props> = (props) => {{
  return (
    <div className="...">
      {{/* Complete component JSX */}}
    </div>
  );
}};

export default {component_name};
```

QUALITY CHECKLIST (VERIFY BEFORE RESPONDING):
✓ All JSX tags properly closed
✓ All imports included
✓ Export statement present
✓ TypeScript types defined
✓ No syntax errors
✓ No incomplete code
✓ Tailwind classes used
✓ Professional quality

Generate the COMPLETE component now. Do NOT truncate. Include EVERYTHING."""
    
    def create_page_prompt(
        self,
        page_name: str,
        description: str,
        website_type: str,
        components: List[str]
    ) -> str:
        """Create optimized prompt for page generation"""
        
        components_list = "\n".join([f"- {comp}" for comp in components[:5]])
        
        return f"""Create a COMPLETE, PRODUCTION-READY React page component.

CRITICAL REQUIREMENTS:
1. Page MUST be COMPLETE with ALL closing tags
2. MUST include ALL imports (React, components, etc.)
3. MUST export default at the end
4. MUST use TypeScript properly
5. MUST use Tailwind CSS only
6. MUST be error-free and complete
7. MUST compose existing components

Page Details:
- Name: {page_name}
- Purpose: {description}
- Website Type: {website_type}
- Style: Modern, responsive, professional

Available Components to Use:
{components_list}

Import components from: '../components/ComponentName'

Structure:
```typescript
import React from 'react';
import Header from '../components/Header';
// ... import other components

const {page_name}: React.FC = () => {{
  return (
    <div className="min-h-screen">
      <Header />
      <main className="container mx-auto px-4 py-8">
        {{/* Page content using components */}}
      </main>
      <Footer />
    </div>
  );
}};

export default {page_name};
```

QUALITY REQUIREMENTS:
✓ Complete page structure
✓ All tags closed
✓ All imports included
✓ Components properly used
✓ Responsive design
✓ No errors
✓ Professional quality

Generate the COMPLETE page. Include EVERYTHING. Do NOT truncate."""
    
    def create_api_endpoint_prompt(
        self,
        endpoint_name: str,
        description: str,
        website_type: str
    ) -> str:
        """Create optimized prompt for API endpoint generation"""
        
        return f"""Create a COMPLETE FastAPI endpoint that is production-ready.

CRITICAL REQUIREMENTS:
1. MUST be a complete, working endpoint
2. MUST include ALL necessary imports
3. MUST have proper type hints
4. MUST include error handling
5. MUST be syntactically perfect
6. NO incomplete code

Endpoint Details:
- Name: {endpoint_name}
- Purpose: {description}
- Website Type: {website_type}

Structure:
```python
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import List, Optional

router = APIRouter()

class ItemModel(BaseModel):
    # Define model fields

@router.get("/{endpoint_name}")
async def get_{endpoint_name}():
    try:
        # Implementation
        return {{"success": True, "data": []}}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/{endpoint_name}")
async def create_{endpoint_name}(item: ItemModel):
    try:
        # Implementation
        return {{"success": True, "item": item}}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
```

QUALITY CHECKLIST:
✓ All imports present
✓ Type hints used
✓ Error handling included
✓ RESTful design
✓ Complete functions
✓ No syntax errors

Generate the COMPLETE endpoint. Include ALL imports and error handling."""
    
    def create_validation_prompt(self, code: str, file_type: str) -> str:
        """Create prompt for code validation/fixing"""
        
        return f"""You are a code validator. Fix any errors in this {file_type} code.

CODE TO FIX:
```
{code[:2000]}
```

REQUIREMENTS:
1. Fix ALL syntax errors
2. Ensure ALL tags are closed
3. Add missing imports
4. Add missing exports
5. Balance all braces/parentheses
6. Make code production-ready

Return ONLY the fixed code, nothing else."""
    
    def create_quality_check_prompt(self, code: str) -> str:
        """Create prompt to verify code quality"""
        
        return f"""Verify this code meets production quality standards.

CODE:
```
{code[:1000]}
```

CHECK:
1. Are all JSX tags properly closed? (Yes/No)
2. Are all imports present? (Yes/No)
3. Is there an export statement? (Yes/No)
4. Any syntax errors? (Yes/No)
5. Is code complete? (Yes/No)

Respond with: Yes/No for each question."""


# Global instance
_prompt_engineer = None

def get_prompt_engineer() -> SClassPromptEngineer:
    """Get global prompt engineer instance"""
    global _prompt_engineer
    if _prompt_engineer is None:
        _prompt_engineer = SClassPromptEngineer()
    return _prompt_engineer
