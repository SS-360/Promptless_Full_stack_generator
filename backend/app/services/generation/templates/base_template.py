"""
Base Template Class
All 8 website templates inherit from this base.
Provides the scaffold, config files, and customization utilities.
"""
from pathlib import Path
from typing import List, Dict, Any
import json
import zipfile
import os


class BaseTemplate:
    """Base class for all hardcoded website templates"""

    website_type: str = "generic"
    template_name: str = "Generic Website"

    def __init__(self, generation_id: str, output_dir: Path):
        self.generation_id = generation_id
        self.output_dir = output_dir

    def customize(self, selected_words: List[str], expectations: str, user_answers: Dict[str, str]) -> Dict[str, str]:
        """
        Returns a dict of replaceable tokens based on user input.
        Subclasses can override to add more tokens.
        """
        name = self._get_site_name(user_answers)
        tagline = expectations.strip() or f"The best {self.website_type} experience"
        features_str = ", ".join(selected_words) if selected_words else "quality, performance, design"
        
        return {
            "{{SITE_NAME}}": name,
            "{{TAGLINE}}": tagline,
            "{{FEATURES}}": features_str,
            "{{WEBSITE_TYPE}}": self.website_type,
            "{{YEAR}}": "2025",
        }

    def _get_site_name(self, user_answers: Dict[str, str]) -> str:
        for key in ("name", "store_name", "blog_name", "company", "agency_name", "restaurant_name"):
            if user_answers.get(key, "").strip():
                return user_answers[key].strip()
        return f"My {self.website_type.title()} Site"

    def _apply_tokens(self, content: str, tokens: Dict[str, str]) -> str:
        for token, value in tokens.items():
            content = content.replace(token, value)
        return content

    def generate(
        self,
        project_path: Path,
        selected_words: List[str],
        expectations: str,
        user_answers: Dict[str, str],
    ) -> int:
        """
        Write all template files to project_path.
        Returns count of files written.
        """
        tokens = self.customize(selected_words, expectations, user_answers)
        files = self.get_files(tokens)
        count = 0
        for relative_path, content in files.items():
            full_path = project_path / relative_path
            full_path.parent.mkdir(parents=True, exist_ok=True)
            full_path.write_text(content, encoding="utf-8")
            count += 1

        # Always write shared config files
        count += self._write_shared_configs(project_path, tokens)
        return count

    def _write_shared_configs(self, project_path: Path, tokens: Dict[str, str]) -> int:
        site_name = tokens.get("{{SITE_NAME}}", "My Website")
        configs = {
            "frontend/vite.config.ts": 'import { defineConfig } from "vite"\nimport react from "@vitejs/plugin-react"\nexport default defineConfig({ plugins: [react()] })\n',
            "frontend/postcss.config.js": 'export default { plugins: { tailwindcss: {}, autoprefixer: {} } }\n',
            "frontend/tsconfig.json": json.dumps({
                "compilerOptions": {
                    "target": "ES2020", "useDefineForClassFields": True,
                    "lib": ["ES2020", "DOM", "DOM.Iterable"], "module": "ESNext",
                    "skipLibCheck": True, "moduleResolution": "bundler",
                    "allowImportingTsExtensions": True, "resolveJsonModule": True,
                    "isolatedModules": True, "noEmit": True, "jsx": "react-jsx",
                    "strict": True,
                }, "include": ["src"]
            }, indent=2),
            "frontend/tailwind.config.js": f'''/** @type {{import('tailwindcss').Config}} */
export default {{
  content: ["./index.html", "./src/**/*.{{js,ts,jsx,tsx}}"],
  theme: {{ extend: {{}} }},
  plugins: [],
}}
''',
            "frontend/index.html": f'''<!doctype html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <title>{site_name}</title>
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  </head>
  <body>
    <div id="root"></div>
    <script type="module" src="/src/main.tsx"></script>
  </body>
</html>
''',
            "frontend/package.json": json.dumps({
                "name": site_name.lower().replace(" ", "-"),
                "version": "1.0.0", "type": "module",
                "scripts": {"dev": "vite", "build": "tsc && vite build", "preview": "vite preview"},
                "dependencies": {
                    "react": "^18.2.0", "react-dom": "^18.2.0",
                    "react-router-dom": "^6.20.0", "axios": "^1.6.5",
                    "lucide-react": "^0.263.1",
                },
                "devDependencies": {
                    "@types/react": "^18.2.21", "@types/react-dom": "^18.2.7",
                    "@vitejs/plugin-react": "^4.2.1", "autoprefixer": "^10.4.16",
                    "postcss": "^8.4.31", "tailwindcss": "^3.4.1",
                    "typescript": "^5.3.3", "vite": "^5.1.4",
                }
            }, indent=2),
            "backend/requirements.txt": "fastapi==0.110.0\nuvicorn[standard]==0.29.0\nsqlalchemy==2.0.25\npydantic==2.6.0\npython-dotenv==1.0.0\nalembic==1.13.1\n",
            "backend/app/__init__.py": "",
            "backend/app/models/__init__.py": "",
            ".gitignore": "node_modules/\n__pycache__/\n*.pyc\nvenv/\ndist/\n.env\n.DS_Store\n",
            "README.md": f"# {site_name}\n\nGenerated by Promptless S-CLASS Generator.\n\n## Setup\n\n### Frontend\n```bash\ncd frontend && npm install && npm run dev\n```\n\n### Backend\n```bash\ncd backend && pip install -r requirements.txt && uvicorn app.main:app --reload\n```\n",
        }
        count = 0
        for relative_path, content in configs.items():
            full_path = project_path / relative_path
            full_path.parent.mkdir(parents=True, exist_ok=True)
            full_path.write_text(content, encoding="utf-8")
            count += 1
        return count

    def get_files(self, tokens: Dict[str, str]) -> Dict[str, str]:
        """Subclasses MUST override this and return {relative_path: content}"""
        raise NotImplementedError
