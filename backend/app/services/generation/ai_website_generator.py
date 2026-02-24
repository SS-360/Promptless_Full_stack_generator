"""
AI Website Generator — File-by-File Strategy
=============================================
Instead of generating every file at once (which hammers rate limits),
this generator:
  1. Creates the full folder/file MANIFEST (no API call needed)
  2. Writes all static / config files immediately (no API call)
  3. For each AI-generated file: calls the LLM → writes the file → next file
     The LLM service already throttles between calls, so we never hit 429.
  4. ZIPs everything up at the end.

User answers from the QuestionCard are injected into every prompt so the
generated site is personalised rather than filled with [placeholder] text.
"""

from pathlib import Path
from typing import List, Optional, Dict, Any
import json
import zipfile
import os
from datetime import datetime
from fastapi import UploadFile
import asyncio

from app.services.llm.llm_service import LocalLLMService
from app.core.config import settings
from app.services.generation.templates import TemplateEngine


# ── Helpers copied from original generator ────────────────────────────────────

import re as _re


def _clean_code(code: str, language: str) -> str:
    """Strip markdown fences and leading explanation lines."""
    code = code.replace(f"```{language}", "").replace("```typescript", "").replace("```tsx", "").replace("```python", "").replace("```jsx", "").replace("```", "")
    lines = code.split('\n')
    cleaned, in_code = [], False
    for line in lines:
        stripped = line.strip()
        if any(m in stripped.lower() for m in ['**explanation', '**to use', '**remember', '**note:', 'this code', 'this component', 'to use this']):
            break
        if not in_code:
            if (stripped.startswith('import ') or stripped.startswith('from ') or
                    stripped.startswith('export ') or stripped.startswith('const ') or
                    stripped.startswith('function ') or stripped.startswith('class ') or
                    stripped.startswith('interface ') or stripped.startswith('type ') or
                    stripped.startswith('async ') or
                    (language == 'python' and (stripped.startswith('def ') or stripped.startswith('@')))):
                in_code = True
        if in_code:
            if stripped and not any(m in stripped for m in ['**', '##', 'Explanation', 'Usage:']):
                cleaned.append(line)
    result = '\n'.join(cleaned).strip()
    if '\n\n**' in result:
        result = result.split('\n\n**')[0]
    return result


def _validate_and_fix_jsx(code: str, component_name: str) -> str:
    """Fix common JSX/TSX syntax errors produced by LLMs."""
    code = code.replace('\r\n', '\n').replace('\r', '\n')

    # Fix self-closing tags split across lines
    code = _re.sub(r'"\s*\n\s*/\s*\n\s*<', '" />\n<', code)
    code = _re.sub(r'}\s*\n\s*/\s*\n\s*<', '} />\n<', code)

    # Orphaned / on its own line
    lines = code.split('\n')
    out = []
    for line in lines:
        if line.strip() in ('/', '/ '):
            if out:
                out[-1] = out[-1].rstrip() + ' />'
        else:
            out.append(line)
    code = '\n'.join(out)

    # Fix missing > before JSX children
    def add_gt(m):
        return m.group(1) + '>\n' + m.group(2)
    code = _re.sub(
        r"""((?:className|onClick|onChange|type|value|src|alt|href|key|id|name|placeholder)=["'][^"']*["'])\s*\n(\s+<)""",
        add_gt, code
    )

    # Invalid Tailwind hex classes
    code = _re.sub(r'bg-#[0-9a-fA-F]{6}', 'bg-blue-600', code)
    code = _re.sub(r'hover:bg-#[0-9a-fA-F]{6}', 'hover:bg-blue-700', code)
    code = _re.sub(r'text-#[0-9a-fA-F]{6}', 'text-blue-600', code)
    code = _re.sub(r'border-#[0-9a-fA-F]{6}', 'border-blue-600', code)

    # Corrupted closing tags
    code = _re.sub(r'</([\w]+)>[^<\s]+>', r'</\1>', code)
    code = _re.sub(r'</([\w]+)>>+', r'</\1>', code)

    # Unterminated JSX comments
    if code.count('{/*') > code.count('*/}'):
        for _ in range(code.count('{/*') - code.count('*/}')):
            code += '\n      */}'

    # Ensure export
    if 'export default' not in code[-300:]:
        code = code.rstrip()
        if not code.endswith('}'):
            code += '\n}'
        code += f'\n\nexport default {component_name};'

    return code


# ── AI output quality checks ─────────────────────────────────────────────────

def _is_valid_ai_output(code: str, role: str) -> bool:
    """
    Return False if the LLM produced an empty/stub file that would cause
    a parse error or render a blank page.  These are the exact patterns
    that caused the 'Unexpected }' errors in the generated project.
    """
    if not code or not code.strip():
        return False

    stripped = code.strip()

    # Stub skeleton: only an import + stray closing brace + export
    # e.g.  "import React from 'react';\n\n\n}\n\nexport default Home;"
    non_empty_lines = [l for l in stripped.splitlines() if l.strip()]
    if len(non_empty_lines) <= 4:
        return False

    # Must contain a function/const/class declaration for TSX files
    if role in ("component", "page"):
        has_function = any(
            kw in code for kw in (
                "function ", "const ", "=> {", "=> (", "class "
            )
        )
        if not has_function:
            return False
        # Must have some JSX
        if "<" not in code or ">" not in code:
            return False

    # Python backend files must at least import fastapi
    if role in ("backend_main", "backend_routes"):
        if "fastapi" not in code.lower():
            return False

    return True


# ── Context helpers ───────────────────────────────────────────────────────────

def _format_answers(user_answers: Dict[str, str]) -> str:
    """Turn the user's Q&A dict into a readable context block for prompts."""
    if not user_answers:
        return ""
    lines = ["USER-PROVIDED CONTEXT (use this for real content — no placeholders):"]
    for k, v in user_answers.items():
        if v and v.strip():
            lines.append(f"  {k}: {v.strip()}")
    return "\n".join(lines)


def _site_name(user_answers: Dict[str, str], website_type: str) -> str:
    """Best-effort site name from answers."""
    for key in ("name", "store_name", "blog_name", "product_name", "agency_name", "company"):
        if user_answers.get(key, "").strip():
            return user_answers[key].strip()
    return f"My {website_type.title()} Site"


# ── File manifest ─────────────────────────────────────────────────────────────

def _build_manifest(website_type: str, features: List[str], spec: Dict[str, Any]) -> Dict[str, Any]:
    """
    Decide EXACTLY which files will be generated before any LLM call.
    Returns a dict of { "relative/path.ext": {"kind": "ai"|"static", ...} }
    """
    manifest = {}

    # ── Frontend components ──────────────────────────────────────────────────
    components = ["Header", "Footer", "Hero", "Card", "Button", "Sidebar",
                  "ContentSection", "FeatureGrid"]
    if "cart" in features or website_type == "e-commerce":
        components += ["ShoppingCart", "ProductCard", "CheckoutForm"]
    if "search" in features:
        components += ["SearchBar"]
    if "gallery" in features or "images" in features:
        components += ["ImageGallery"]
    if "testimonials" in features or "reviews" in features:
        components += ["TestimonialCard"]
    if "form" in features or "contact" in features:
        components += ["ContactForm"]
    if "modal" in features:
        components += ["Modal"]
    if "carousel" in features or "slider" in features:
        components += ["Carousel"]
    if "accordion" in features or "faq" in features:
        components += ["Accordion"]
    # dedup
    seen: set = set()
    components = [c for c in components if not (c in seen or seen.add(c))]

    for comp in components:
        manifest[f"frontend/src/components/{comp}.tsx"] = {"kind": "ai", "name": comp, "role": "component"}

    # ── Frontend pages ───────────────────────────────────────────────────────
    pages = list(spec.get("pages", ["Home", "About", "Services", "Contact"]))
    if website_type == "e-commerce":
        pages += ["Products", "Cart", "Checkout"]
    elif website_type == "blog":
        pages += ["Blog", "BlogPost"]
    elif website_type == "portfolio":
        pages += ["Portfolio", "Resume"]
    elif website_type in ("corporate", "agency"):
        pages += ["Team", "Careers"]
    pages += ["FAQ", "NotFound"]
    if "pricing" in features:
        pages.append("Pricing")
    # dedup
    seen = set()
    pages = [p for p in pages if not (p in seen or seen.add(p))]

    for page in pages:
        manifest[f"frontend/src/pages/{page}.tsx"] = {"kind": "ai", "name": page, "role": "page"}

    # ── Frontend static/config files (no LLM needed) ─────────────────────────
    manifest["frontend/src/hooks/useApi.ts"]           = {"kind": "static"}
    manifest["frontend/src/hooks/useForm.ts"]          = {"kind": "static"}
    manifest["frontend/src/hooks/useLocalStorage.ts"]  = {"kind": "static"}
    manifest["frontend/src/utils/validation.ts"]       = {"kind": "static"}
    manifest["frontend/src/utils/format.ts"]           = {"kind": "static"}
    manifest["frontend/src/utils/constants.ts"]        = {"kind": "static"}
    manifest["frontend/src/types/index.ts"]            = {"kind": "static"}
    manifest["frontend/src/index.css"]                 = {"kind": "static"}
    manifest["frontend/src/main.tsx"]                  = {"kind": "static"}
    manifest["frontend/src/App.tsx"]                   = {"kind": "deferred"}   # built after pages known
    manifest["frontend/index.html"]                    = {"kind": "static"}
    manifest["frontend/package.json"]                  = {"kind": "static"}
    manifest["frontend/vite.config.ts"]                = {"kind": "static"}
    manifest["frontend/tsconfig.json"]                 = {"kind": "static"}
    manifest["frontend/tsconfig.node.json"]            = {"kind": "static"}
    manifest["frontend/tailwind.config.js"]            = {"kind": "static"}
    manifest["frontend/postcss.config.js"]             = {"kind": "static"}

    # ── Backend: main + routes need LLM; everything else is static ───────────
    manifest["backend/app/main.py"]                    = {"kind": "ai", "name": "main", "role": "backend_main"}
    manifest["backend/app/api/routes.py"]              = {"kind": "ai", "name": "routes", "role": "backend_routes"}
    manifest["backend/app/schemas/models.py"]          = {"kind": "static"}
    manifest["backend/app/core/config.py"]             = {"kind": "static"}
    manifest["backend/app/core/middleware.py"]         = {"kind": "static"}
    manifest["backend/requirements.txt"]               = {"kind": "static"}
    manifest["backend/Dockerfile"]                     = {"kind": "static"}
    manifest[".env.example"]                           = {"kind": "static"}
    manifest["docker-compose.yml"]                     = {"kind": "static"}
    manifest["Makefile"]                               = {"kind": "static"}
    manifest["README.md"]                              = {"kind": "static"}

    return manifest


# ── Static file content builders ─────────────────────────────────────────────

def _static_content(rel_path: str, website_type: str, spec: Dict[str, Any],
                    user_answers: Dict[str, str], pages: List[str]) -> str:
    """Return the verbatim content for every static file."""
    name  = _site_name(user_answers, website_type)
    prim  = spec.get("colors", {}).get("primary",   "#3B82F6")
    sec   = spec.get("colors", {}).get("secondary", "#8B5CF6")
    acc   = spec.get("colors", {}).get("accent",    "#EC4899")
    bg    = spec.get("colors", {}).get("background","#F9FAFB")

    # ── Hooks ────────────────────────────────────────────────────────────────
    if rel_path == "frontend/src/hooks/useApi.ts":
        return """import { useState, useEffect } from 'react';
import axios from 'axios';

export const useApi = <T,>(url: string) => {
  const [data, setData] = useState<T | null>(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<Error | null>(null);

  useEffect(() => {
    const fetchData = async () => {
      try {
        const response = await axios.get<T>(url);
        setData(response.data);
      } catch (err) {
        setError(err as Error);
      } finally {
        setLoading(false);
      }
    };
    fetchData();
  }, [url]);

  return { data, loading, error };
};
export default useApi;
"""

    if rel_path == "frontend/src/hooks/useForm.ts":
        return """import { useState, ChangeEvent, FormEvent } from 'react';

interface UseFormReturn<T> {
  values: T;
  handleChange: (e: ChangeEvent<HTMLInputElement | HTMLTextAreaElement>) => void;
  handleSubmit: (callback: () => void) => (e: FormEvent) => void;
  resetForm: () => void;
}

export const useForm = <T extends Record<string, any>>(initialValues: T): UseFormReturn<T> => {
  const [values, setValues] = useState<T>(initialValues);
  const handleChange = (e: ChangeEvent<HTMLInputElement | HTMLTextAreaElement>) => {
    const { name, value } = e.target;
    setValues(prev => ({ ...prev, [name]: value }));
  };
  const handleSubmit = (callback: () => void) => (e: FormEvent) => {
    e.preventDefault();
    callback();
  };
  const resetForm = () => setValues(initialValues);
  return { values, handleChange, handleSubmit, resetForm };
};
export default useForm;
"""

    if rel_path == "frontend/src/hooks/useLocalStorage.ts":
        return """import { useState } from 'react';

export const useLocalStorage = <T,>(key: string, initialValue: T) => {
  const [storedValue, setStoredValue] = useState<T>(() => {
    try {
      const item = window.localStorage.getItem(key);
      return item ? JSON.parse(item) : initialValue;
    } catch {
      return initialValue;
    }
  });
  const setValue = (value: T | ((val: T) => T)) => {
    try {
      const v = value instanceof Function ? value(storedValue) : value;
      setStoredValue(v);
      window.localStorage.setItem(key, JSON.stringify(v));
    } catch {}
  };
  return [storedValue, setValue] as const;
};
export default useLocalStorage;
"""

    if rel_path == "frontend/src/utils/validation.ts":
        return r"""export const validateEmail = (email: string) => /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email);
export const validateRequired = (v: string) => v.trim().length > 0;
export const validateMinLength = (v: string, n: number) => v.length >= n;
export const validateMaxLength = (v: string, n: number) => v.length <= n;
export const validatePhone = (p: string) => /^[\d\s\-\+\(\)]+$/.test(p) && p.replace(/\D/g,'').length >= 10;
"""

    if rel_path == "frontend/src/utils/format.ts":
        return """export const formatCurrency = (n: number, c = 'USD') =>
  new Intl.NumberFormat('en-US', { style: 'currency', currency: c }).format(n);

export const formatDate = (d: string | Date) =>
  new Date(d).toLocaleDateString('en-US', { year: 'numeric', month: 'long', day: 'numeric' });

export const truncateText = (t: string, max: number) =>
  t.length <= max ? t : t.slice(0, max) + '...';
"""

    if rel_path == "frontend/src/utils/constants.ts":
        safe = name.replace("'", "\\'")
        tag  = str(spec.get("tagline", "Welcome")).replace("'", "\\'")
        return f"""export const API_BASE_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000';
export const SITE_NAME = '{safe}';
export const SITE_TAGLINE = '{tag}';
export const COLORS = {{
  primary: '{prim}',
  secondary: '{sec}',
  accent: '{acc}',
  background: '{bg}',
}};
export const ROUTES = {{
  HOME: '/',
  ABOUT: '/about',
  CONTACT: '/contact',
  PRODUCTS: '/products',
  BLOG: '/blog',
}};
"""

    if rel_path == "frontend/src/types/index.ts":
        return """export interface User { id: string; name: string; email: string; avatar?: string; }
export interface Product { id: string; name: string; description: string; price: number; image: string; category: string; }
export interface CartItem { productId: string; quantity: number; price: number; }
export interface BlogPost { id: string; title: string; content: string; author: string; date: string; tags: string[]; }
export interface ContactForm { name: string; email: string; subject?: string; message: string; }
export interface ApiResponse<T> { data: T; message?: string; success: boolean; }
"""

    if rel_path == "frontend/src/index.css":
        return """@tailwind base;
@tailwind components;
@tailwind utilities;

:root { font-family: Inter, system-ui, Avenir, Helvetica, Arial, sans-serif; line-height: 1.5; }
body { margin: 0; min-height: 100vh; }
"""

    if rel_path == "frontend/src/main.tsx":
        return """import React from 'react'
import ReactDOM from 'react-dom/client'
import App from './App'
import './index.css'

ReactDOM.createRoot(document.getElementById('root')!).render(
  <React.StrictMode>
    <App />
  </React.StrictMode>,
)
"""

    if rel_path == "frontend/index.html":
        return f"""<!doctype html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <title>{name}</title>
  </head>
  <body>
    <div id="root"></div>
    <script type="module" src="/src/main.tsx"></script>
  </body>
</html>
"""

    if rel_path == "frontend/package.json":
        return json.dumps({
            "name": website_type.replace(" ", "-") + "-website",
            "version": "1.0.0",
            "type": "module",
            "scripts": {"dev": "vite", "build": "vite build", "preview": "vite preview"},
            "dependencies": {
                "react": "^18.2.0", "react-dom": "^18.2.0",
                "react-router-dom": "^6.20.0", "axios": "^1.6.5",
                "lucide-react": "^0.294.0"
            },
            "devDependencies": {
                "@types/react": "^18.2.21", "@types/react-dom": "^18.2.7",
                "@vitejs/plugin-react": "^4.2.1", "autoprefixer": "^10.4.16",
                "postcss": "^8.4.31", "tailwindcss": "^3.4.1",
                "typescript": "^5.3.3", "vite": "^5.1.4"
            }
        }, indent=2)

    if rel_path == "frontend/vite.config.ts":
        return "import { defineConfig } from 'vite'\nimport react from '@vitejs/plugin-react'\n\nexport default defineConfig({ plugins: [react()] })\n"

    if rel_path == "frontend/tsconfig.json":
        return """{
  "compilerOptions": {
    "target": "ES2020", "useDefineForClassFields": true,
    "lib": ["ES2020", "DOM", "DOM.Iterable"], "module": "ESNext",
    "skipLibCheck": true, "moduleResolution": "bundler",
    "allowImportingTsExtensions": true, "resolveJsonModule": true,
    "isolatedModules": true, "noEmit": true, "jsx": "react-jsx",
    "strict": true, "noUnusedLocals": false, "noUnusedParameters": false,
    "noFallthroughCasesInSwitch": true
  },
  "include": ["src"],
  "references": [{ "path": "./tsconfig.node.json" }]
}
"""

    if rel_path == "frontend/tsconfig.node.json":
        return """{
  "compilerOptions": {
    "composite": true, "skipLibCheck": true,
    "module": "ESNext", "moduleResolution": "bundler",
    "allowSyntheticDefaultImports": true
  },
  "include": ["vite.config.ts"]
}
"""

    if rel_path == "frontend/tailwind.config.js":
        return """/** @type {import('tailwindcss').Config} */
export default {
  content: ["./index.html", "./src/**/*.{js,ts,jsx,tsx}"],
  theme: { extend: {} },
  plugins: [],
}
"""

    if rel_path == "frontend/postcss.config.js":
        return "export default { plugins: { tailwindcss: {}, autoprefixer: {} } }\n"

    # ── Backend static files ─────────────────────────────────────────────────
    if rel_path == "backend/app/schemas/models.py":
        return """from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import datetime

class ContactRequest(BaseModel):
    name: str = Field(..., min_length=1, max_length=100)
    email: str
    message: str = Field(..., min_length=10)

class ItemBase(BaseModel):
    title: str
    description: Optional[str] = None
    price: Optional[float] = Field(None, ge=0)

class ItemCreate(ItemBase):
    pass

class ItemResponse(ItemBase):
    id: int
    created_at: datetime
    class Config:
        from_attributes = True
"""

    if rel_path == "backend/app/core/config.py":
        return """from pydantic_settings import BaseSettings
from typing import Optional

class Settings(BaseSettings):
    app_name: str = "Generated Website API"
    debug: bool = True
    cors_origins: list = ["http://localhost:5173", "http://localhost:3000"]
    database_url: str = "sqlite:///./app.db"
    secret_key: str = "change-this-secret-key-in-production"
    class Config:
        env_file = ".env"

settings = Settings()
"""

    if rel_path == "backend/app/core/middleware.py":
        return """from fastapi import Request
import time, logging
logger = logging.getLogger(__name__)

async def log_requests(request: Request, call_next):
    start = time.time()
    response = await call_next(request)
    logger.info(f"{request.method} {request.url} - {time.time()-start:.2f}s")
    return response
"""

    if rel_path == "backend/requirements.txt":
        return "fastapi==0.110.0\nuvicorn[standard]==0.29.0\npydantic==2.6.0\npydantic-settings==2.2.1\npython-dotenv==1.0.0\npython-multipart==0.0.9\n"

    if rel_path == "backend/Dockerfile":
        return """FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
EXPOSE 8000
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000", "--reload"]
"""

    if rel_path == ".env.example":
        return f"""PORT=8000
DEBUG=True
DATABASE_URL=sqlite:///./app.db
SECRET_KEY=change-this-secret-key-in-production
VITE_API_URL=http://localhost:8000
VITE_APP_NAME={name}
"""

    if rel_path == "docker-compose.yml":
        return f"""version: '3.8'
services:
  frontend:
    build: ./frontend
    ports: ["5173:5173"]
    environment:
      - VITE_API_URL=http://localhost:8000
    depends_on: [backend]
  backend:
    build: ./backend
    ports: ["8000:8000"]
    environment:
      - DEBUG=True
"""

    if rel_path == "Makefile":
        return """install:
\tcd frontend && npm install
\tcd backend && pip install -r requirements.txt
dev:
\tcd backend && uvicorn app.main:app --reload &
\tcd frontend && npm run dev
build:
\tcd frontend && npm run build
"""

    if rel_path == "README.md":
        return f"""# {name}

Generated by Promptless AI Website Generator.

## Setup

### Frontend
```bash
cd frontend && npm install && npm run dev
```

### Backend
```bash
cd backend && pip install -r requirements.txt && uvicorn app.main:app --reload
```

Generated: {datetime.now().strftime('%Y-%m-%d %H:%M')}
"""

    return f"// {rel_path} — placeholder\n"


# ── App.tsx builder (deferred — needs page list) ─────────────────────────────

def _build_app_tsx(pages: List[str]) -> str:
    imports, routes, nav = [], [], []
    for page in pages:
        comp = ''.join(c for c in page if c.isalnum())
        if page == "NotFound":
            imports.append(f"import {comp} from './pages/{page}';")
            routes.append(f'<Route path="*" element={{<{comp} />}} />')
            continue
        path = "/" if page == "Home" else f"/{page.lower()}"
        imports.append(f"import {comp} from './pages/{page}';")
        routes.append(f'<Route path="{path}" element={{<{comp} />}} />')
        if page in ("Home", "About", "Services", "Products", "Contact", "Blog", "Portfolio"):
            nav.append(f'<Link to="{path}" className="hover:text-cyan-400 transition">{page}</Link>')

    imp_str   = "\n".join(imports) or "import Home from './pages/Home';"
    route_str = "\n          ".join(routes) or '<Route path="/" element={<div>Loading…</div>} />'
    nav_str   = "\n            ".join(nav) or '<Link to="/" className="hover:text-cyan-400 transition">Home</Link>'

    return f"""import {{ BrowserRouter as Router, Routes, Route, Link }} from 'react-router-dom';
{imp_str}

export default function App() {{
  return (
    <Router>
      <div className="min-h-screen">
        <nav className="bg-gray-900 text-white p-4">
          <div className="container mx-auto flex gap-6">
            {nav_str}
          </div>
        </nav>
        <Routes>
          {route_str}
        </Routes>
      </div>
    </Router>
  );
}}
"""


# ── Main Generator class ──────────────────────────────────────────────────────

class AIWebsiteGenerator:
    """File-by-file AI website generator with built-in rate-limit safety."""

    def __init__(self, generation_id: str):
        self.generation_id = generation_id
        self.output_dir = Path(settings.output_dir) / generation_id
        self.output_dir.mkdir(parents=True, exist_ok=True)

    async def generate(
        self,
        website_type: str,
        selected_words: List[str],
        expectations: str,
        model: str,
        uploaded_files: List[UploadFile],
        user_answers: Optional[Dict[str, str]] = None,
        force_template: bool = False,
    ) -> Dict[str, Any]:
        user_answers = user_answers or {}

        # Explicit template-first request (e.g. user clicked "Use Template")
        if force_template:
            print("\n🎨 force_template=True — skipping LLM, using hardcoded template directly.\n")
            return await self._fallback_to_template(
                website_type, selected_words, user_answers, expectations, uploaded_files
            )

        try:
            return await self._generate_with_llm(
                website_type, selected_words, expectations, model, uploaded_files, user_answers
            )
        except Exception as e:
            print(f"\n❌ LLM generation crashed: {e}\n⚠️  Activating template fallback…\n")
            return await self._fallback_to_template(
                website_type, selected_words, user_answers, expectations, uploaded_files
            )

    async def _generate_with_llm(
        self,
        website_type: str,
        selected_words: List[str],
        expectations: str,
        model: str,
        uploaded_files: List[UploadFile],
        user_answers: Dict[str, str],
    ) -> Dict[str, Any]:
        llm = LocalLLMService(model=model)
        project_path = self.output_dir / "website"

        print(f"\n{'='*60}")
        print(f"🏗  PROMPTLESS — starting generation {self.generation_id}")
        print(f"    Type: {website_type}  |  Features: {selected_words}")
        print(f"{'='*60}\n")

        # ── Step 1: Ask the LLM for a site spec (one single call) ────────────
        print("📋 Step 1/5  Generating site specification…")
        spec = await self._create_spec(llm, website_type, selected_words,
                                       expectations, user_answers)

        # ── Step 2: Build the file manifest (no API calls) ───────────────────
        print("📁 Step 2/5  Building file manifest…")
        manifest = _build_manifest(website_type, selected_words, spec)
        page_names = [
            v["name"] for v in manifest.values()
            if v.get("role") == "page"
        ]

        # ── Step 3: Create all folders ───────────────────────────────────────
        print("📂 Step 3/5  Creating folder structure…")
        self._create_folders(project_path, manifest)

        # ── Step 4: Write every file (static instantly, ai one-by-one) ───────
        print(f"✍️  Step 4/5  Writing {len(manifest)} files…")
        files_written = 0
        ai_attempted  = 0
        ai_failed     = 0
        answer_ctx   = _format_answers(user_answers)
        ctx = {
            "website_type": website_type,
            "features": selected_words,
            "spec": spec,
            "answer_ctx": answer_ctx,
            "site_name": _site_name(user_answers, website_type),
        }

        for rel_path, meta in manifest.items():
            abs_path = project_path / rel_path
            abs_path.parent.mkdir(parents=True, exist_ok=True)

            kind = meta.get("kind")

            if kind == "static":
                content = _static_content(rel_path, website_type, spec, user_answers, page_names)
                abs_path.write_text(content, encoding="utf-8")
                print(f"  ✔ static  {rel_path}")
                files_written += 1

            elif kind == "deferred":
                # App.tsx — build once all pages are known
                content = _build_app_tsx(page_names)
                abs_path.write_text(content, encoding="utf-8")
                print(f"  ✔ deferred {rel_path}")
                files_written += 1

            elif kind == "ai":
                role = meta.get("role", "")
                name = meta.get("name", "")
                ai_attempted += 1
                print(f"  🤖 ai     {rel_path}  ({role}:{name})")
                try:
                    code = await self._generate_one_file(llm, rel_path, role, name, ctx)
                except Exception as file_err:
                    print(f"  ❌ LLM error on {rel_path}: {file_err}")
                    code = ""

                if _is_valid_ai_output(code, role):
                    abs_path.write_text(code, encoding="utf-8")
                    files_written += 1
                else:
                    ai_failed += 1
                    print(f"  ⚠️  stub/empty output for {rel_path} — skipping (fail {ai_failed}/{ai_attempted})")
                    # Early exit: if ≥4 AI files attempted and >50% are stubs, bail now
                    if ai_attempted >= 4 and ai_failed / ai_attempted > 0.5:
                        print(f"\n⚠️  {ai_failed}/{ai_attempted} AI files failed — switching to template early.\n")
                        import shutil
                        shutil.rmtree(project_path, ignore_errors=True)
                        return await self._fallback_to_template(
                            website_type, selected_words, user_answers, expectations, uploaded_files
                        )

        # ── Post-loop check: if most AI files failed, use template ────────────
        if ai_attempted > 0 and ai_failed / ai_attempted > 0.5:
            print(f"\n⚠️  {ai_failed}/{ai_attempted} AI files were stubs — falling back to template.\n")
            import shutil
            shutil.rmtree(project_path, ignore_errors=True)
            return await self._fallback_to_template(
                website_type, selected_words, user_answers, expectations, uploaded_files
            )

        # ── Step 5: Handle uploads + ZIP ─────────────────────────────────────
        print("📦 Step 5/5  Packaging…")
        if uploaded_files:
            uploads_dir = project_path / "frontend" / "public" / "uploads"
            uploads_dir.mkdir(parents=True, exist_ok=True)
            for f in uploaded_files:
                if f.filename:
                    (uploads_dir / f.filename).write_bytes(await f.read())

        zip_path = await self._create_zip(project_path)

        # ── Final safety net: very few total files means something went very wrong ──
        if files_written < 10:
            print(f"\n⚠️  Only {files_written} files generated — falling back to hardcoded template.\n")
            import shutil
            shutil.rmtree(project_path, ignore_errors=True)
            return await self._fallback_to_template(
                website_type, selected_words, user_answers, expectations, uploaded_files
            )

        print(f"\n✅ Done — {files_written} files  →  {zip_path}\n")

        return {
            "generation_id": self.generation_id,
            "output_path": str(zip_path),
            "files_created": files_written,
            "website_type": website_type,
            "timestamp": datetime.now().isoformat(),
            "source": "ai",
        }

    async def _fallback_to_template(
        self,
        website_type: str,
        selected_words: List[str],
        user_answers: Dict[str, str],
        expectations: str,
        uploaded_files: List[UploadFile],
    ) -> Dict[str, Any]:
        """
        Fallback: write hardcoded template files and ZIP them up.
        Called when LLM generation produces too few files or fails entirely.
        """
        print("\n🔄 Using hardcoded S-CLASS template as fallback…\n")
        engine = TemplateEngine()
        file_map = engine.generate(
            website_type=website_type,
            selected_words=selected_words,
            user_answers=user_answers,
            expectations=expectations,
        )

        project_path = self.output_dir / "website"
        files_written = 0

        for rel_path, content in file_map.items():
            abs_path = project_path / rel_path
            abs_path.parent.mkdir(parents=True, exist_ok=True)
            abs_path.write_text(content, encoding="utf-8")
            files_written += 1

        # Handle uploaded files
        if uploaded_files:
            uploads_dir = project_path / "frontend" / "public" / "uploads"
            uploads_dir.mkdir(parents=True, exist_ok=True)
            for f in uploaded_files:
                if f.filename:
                    (uploads_dir / f.filename).write_bytes(await f.read())

        zip_path = await self._create_zip(project_path)
        print(f"\n✅ Template fallback done — {files_written} files  →  {zip_path}\n")

        return {
            "generation_id": self.generation_id,
            "output_path": str(zip_path),
            "files_created": files_written,
            "website_type": website_type,
            "timestamp": datetime.now().isoformat(),
            "source": "template_fallback",
        }


    # ── Private helpers ───────────────────────────────────────────────────────

    async def _create_spec(self, llm: LocalLLMService, website_type: str,
                           features: List[str], expectations: str,
                           user_answers: Dict[str, str]) -> Dict[str, Any]:
        answer_ctx = _format_answers(user_answers)
        prompt = f"""Create a website specification JSON for a {website_type} website.
Features: {', '.join(features)}
{answer_ctx}
{f'Extra requirements: {expectations}' if expectations else ''}

Respond ONLY with valid JSON:
{{
  "name": "site name",
  "tagline": "catchy tagline",
  "colors": {{"primary":"#hex","secondary":"#hex","accent":"#hex","background":"#hex"}},
  "pages": ["Home","About",...],
  "style": "visual style description"
}}"""
        try:
            raw = await llm.generate_text(prompt, max_tokens=1000)
            start, end = raw.find('{'), raw.rfind('}') + 1
            return json.loads(raw[start:end])
        except Exception:
            site_name = _site_name(user_answers, website_type)
            return {
                "name": site_name,
                "tagline": "Welcome to our website",
                "colors": {"primary":"#3B82F6","secondary":"#8B5CF6",
                           "accent":"#EC4899","background":"#F9FAFB"},
                "pages": ["Home","About","Services","Contact"],
                "style": "modern and clean",
            }

    def _create_folders(self, project_path: Path, manifest: Dict[str, Any]) -> None:
        folders = set()
        for rel_path in manifest:
            folders.add((project_path / rel_path).parent)
        # Extra standard dirs
        for extra in [
            "frontend/src/components", "frontend/src/pages",
            "frontend/src/hooks", "frontend/src/utils", "frontend/src/types",
            "frontend/public", "backend/app/api", "backend/app/core",
            "backend/app/schemas", "backend/app/models",
        ]:
            folders.add(project_path / extra)
        for folder in folders:
            folder.mkdir(parents=True, exist_ok=True)

    async def _generate_one_file(self, llm: LocalLLMService,
                                  rel_path: str, role: str, name: str,
                                  ctx: Dict[str, Any]) -> str:
        """Build a prompt for ONE file, call the LLM, clean, return code."""
        spec      = ctx["spec"]
        wtype     = ctx["website_type"]
        features  = ctx["features"]
        answer_ctx = ctx["answer_ctx"]
        site_name = ctx["site_name"]
        prim      = spec.get("colors", {}).get("primary",   "#3B82F6")
        sec       = spec.get("colors", {}).get("secondary", "#8B5CF6")

        if role == "component":
            prompt = f"""Write a complete TypeScript React component called {name} for a {wtype} website.

{answer_ctx}

Design:
- Primary color: {prim}  Secondary: {sec}
- Site name: {site_name}
- Features needed: {', '.join(features)}
- Style: {spec.get('style','modern')}

Rules:
1. Start with: import React from "react";
2. Use Tailwind CSS only — no inline styles
3. Use realistic content from the USER-PROVIDED CONTEXT above — no [placeholders]
4. Minimum 60 lines
5. End with: export default {name};

Output ONLY the TypeScript code — no markdown fences, no explanation."""

        elif role == "page":
            prompt = f"""Write a complete TypeScript React page called {name} for a {wtype} website.

{answer_ctx}

Design:
- Primary color: {prim}  Secondary: {sec}
- Site name: {site_name}
- Features: {', '.join(features)}

Rules:
1. Start with: import React from "react";
2. Use Tailwind CSS only
3. Fill content from USER-PROVIDED CONTEXT — no [placeholders] or generic text
4. Minimum 80 lines with real sections and content
5. End with: export default {name};

Output ONLY the TypeScript code — no markdown, no explanation."""

        elif role == "backend_main":
            prompt = f"""Write a FastAPI main.py for a {wtype} website backend.
Features: {', '.join(features)}
Include: CORS, health endpoint, router imports, global exception handler.
Output ONLY Python code."""

        elif role == "backend_routes":
            prompt = f"""Write FastAPI routes for a {wtype} website.
Features: {', '.join(features)}
Include relevant GET/POST endpoints with proper async handlers and error handling.
Output ONLY Python code."""

        else:
            prompt = f"Write the code for {rel_path} for a {wtype} website. Output ONLY code."

        lang = "python" if rel_path.endswith(".py") else "typescript"
        raw  = await llm.generate_text(prompt, max_tokens=5000)
        code = _clean_code(raw, lang)

        if lang == "typescript":
            code = _validate_and_fix_jsx(code, name)
            if "import React" not in code:
                code = "import React from 'react';\n\n" + code
            if "export default" not in code:
                code += f"\n\nexport default {name};"
        else:
            if role == "backend_routes" and "from fastapi" not in code:
                code = "from fastapi import APIRouter, HTTPException\nfrom typing import List\n\n" + code

        return code

    async def _create_zip(self, project_path: Path) -> Path:
        zip_path = self.output_dir / f"{self.generation_id}.zip"
        with zipfile.ZipFile(zip_path, 'w', zipfile.ZIP_DEFLATED) as zf:
            for root, _, files in os.walk(project_path):
                for file in files:
                    fp = Path(root) / file
                    zf.write(fp, fp.relative_to(project_path))
        return zip_path
