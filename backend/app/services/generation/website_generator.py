from pathlib import Path
from typing import List, Optional, Dict, Any
import json
import shutil
import zipfile
import os
from datetime import datetime
from fastapi import UploadFile

from app.services.llm.llm_service import LocalLLMService
from app.core.config import settings


class WebsiteGenerator:
    """Generate complete full-stack websites"""
    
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
        uploaded_files: List[UploadFile]
    ) -> Dict[str, Any]:
        """
        Generate a complete website
        
        Returns:
            Dict with generation results
        """
        # Initialize LLM service
        llm = LocalLLMService(model=model)
        
        # Step 1: Analyze intent
        intent = await self._analyze_intent(
            llm, website_type, selected_words, expectations
        )
        
        # Step 2: Generate master prompt
        master_prompt = await self._generate_master_prompt(
            llm, intent, selected_words, expectations
        )
        
        # Step 3: Create project structure
        project_path = self.output_dir / "website"
        await self._create_project_structure(
            project_path, website_type, selected_words
        )
        
        # Step 4: Generate files
        files_created = await self._generate_files(
            project_path, website_type, selected_words, expectations, llm
        )
        
        # Step 5: Handle uploaded files
        if uploaded_files:
            await self._process_uploaded_files(project_path, uploaded_files)
        
        # Step 6: Create ZIP file
        zip_path = await self._create_zip(project_path)
        
        return {
            "generation_id": self.generation_id,
            "output_path": str(zip_path),
            "files_created": files_created,
            "website_type": website_type,
            "timestamp": datetime.now().isoformat()
        }
    
    async def _analyze_intent(
        self,
        llm: LocalLLMService,
        website_type: str,
        selected_words: List[str],
        expectations: str
    ) -> str:
        """Analyze user intent"""
        prompt = f"""
        Analyze the following website requirements and provide a brief intent summary:
        
        Website Type: {website_type}
        Selected Features: {', '.join(selected_words)}
        User Expectations: {expectations}
        
        Provide a 2-3 sentence analysis of what the user wants.
        """
        
        return await llm.generate_text(prompt, max_tokens=500)
    
    async def _generate_master_prompt(
        self,
        llm: LocalLLMService,
        intent: str,
        selected_words: List[str],
        expectations: str
    ) -> str:
        """Generate master prompt for code generation"""
        prompt = f"""
        Create a detailed technical specification for website generation:
        
        Intent: {intent}
        Features: {', '.join(selected_words)}
        Expectations: {expectations}
        
        Provide technical requirements in 3-4 sentences.
        """
        
        return await llm.generate_text(prompt, max_tokens=1000)
    
    async def _create_project_structure(
        self,
        project_path: Path,
        website_type: str,
        selected_words: List[str]
    ):
        """Create the folder structure"""
        # Frontend structure
        frontend = project_path / "frontend"
        (frontend / "src" / "pages").mkdir(parents=True, exist_ok=True)
        (frontend / "src" / "components").mkdir(parents=True, exist_ok=True)
        (frontend / "src" / "services").mkdir(parents=True, exist_ok=True)
        (frontend / "src" / "hooks").mkdir(parents=True, exist_ok=True)
        (frontend / "src" / "styles").mkdir(parents=True, exist_ok=True)
        (frontend / "public").mkdir(parents=True, exist_ok=True)
        
        # Backend structure
        backend = project_path / "backend"
        (backend / "app" / "api" / "v1").mkdir(parents=True, exist_ok=True)
        (backend / "app" / "models").mkdir(parents=True, exist_ok=True)
        (backend / "app" / "schemas").mkdir(parents=True, exist_ok=True)
        (backend / "app" / "services").mkdir(parents=True, exist_ok=True)
    
    async def _generate_files(
        self,
        project_path: Path,
        website_type: str,
        selected_words: List[str],
        expectations: str,
        llm: LocalLLMService
    ) -> int:
        """Generate all necessary files"""
        files_created = 0
        
        # Generate frontend files
        files_created += await self._generate_frontend_files(
            project_path / "frontend", website_type, selected_words
        )
        
        # Generate backend files
        files_created += await self._generate_backend_files(
            project_path / "backend", website_type, selected_words
        )
        
        # Generate config files
        files_created += await self._generate_config_files(
            project_path, website_type
        )
        
        return files_created
    
    async def _generate_frontend_files(
        self,
        frontend_path: Path,
        website_type: str,
        selected_words: List[str]
    ) -> int:
        """Generate frontend React files"""
        files_created = 0
        
        # package.json
        package_json = {
            "name": f"{website_type}-website",
            "version": "1.0.0",
            "type": "module",
            "scripts": {
                "dev": "vite",
                "build": "vite build",
                "preview": "vite preview"
            },
            "dependencies": {
                "react": "^18.2.0",
                "react-dom": "^18.2.0",
                "react-router-dom": "^6.20.0",
                "axios": "^1.6.5"
            },
            "devDependencies": {
                "@types/react": "^18.2.21",
                "@types/react-dom": "^18.2.7",
                "@vitejs/plugin-react": "^4.2.1",
                "autoprefixer": "^10.4.16",
                "postcss": "^8.4.31",
                "tailwindcss": "^3.4.1",
                "typescript": "^5.3.3",
                "vite": "^5.1.4"
            }
        }
        (frontend_path / "package.json").write_text(json.dumps(package_json, indent=2))
        files_created += 1
        
        # vite.config.ts
        vite_config = """import { defineConfig } from 'vite'
import react from '@vitejs/plugin-react'

export default defineConfig({
  plugins: [react()],
})
"""
        (frontend_path / "vite.config.ts").write_text(vite_config)
        files_created += 1
        
        # tsconfig.json
        tsconfig = {
            "compilerOptions": {
                "target": "ES2020",
                "useDefineForClassFields": True,
                "lib": ["ES2020", "DOM", "DOM.Iterable"],
                "module": "ESNext",
                "skipLibCheck": True,
                "moduleResolution": "bundler",
                "allowImportingTsExtensions": True,
                "resolveJsonModule": True,
                "isolatedModules": True,
                "noEmit": True,
                "jsx": "react-jsx",
                "strict": True,
                "noUnusedLocals": True,
                "noUnusedParameters": True,
                "noFallthroughCasesInSwitch": True
            },
            "include": ["src"],
            "references": [{"path": "./tsconfig.node.json"}]
        }
        (frontend_path / "tsconfig.json").write_text(json.dumps(tsconfig, indent=2))
        files_created += 1
        
        # Generate pages
        pages_created = await self._generate_pages(
            frontend_path / "src" / "pages", website_type, selected_words
        )
        files_created += pages_created
        
        # Generate main files
        files_created += await self._generate_main_files(
            frontend_path / "src", website_type
        )
        
        return files_created
    
    async def _generate_pages(
        self,
        pages_path: Path,
        website_type: str,
        selected_words: List[str]
    ) -> int:
        """Generate page components"""
        files_created = 0
        
        # Determine which pages to create based on website type and selected words
        pages_to_create = ["Home", "About", "Contact"]
        
        # Add type-specific pages
        if website_type == "e-commerce":
            pages_to_create.extend(["Products", "Cart", "Checkout"])
        elif website_type == "blog":
            pages_to_create.extend(["Blog", "Article"])
        elif website_type == "portfolio":
            pages_to_create.extend(["Projects", "Skills"])
        elif website_type == "saas":
            pages_to_create.extend(["Features", "Pricing", "Dashboard"])
        elif website_type == "restaurant":
            pages_to_create.extend(["Menu", "Reservations"])
        
        # Generate each page
        for page_name in pages_to_create:
            page_content = self._generate_page_component(page_name, website_type)
            (pages_path / f"{page_name}.tsx").write_text(page_content)
            files_created += 1
        
        return files_created
    
    def _generate_page_component(self, page_name: str, website_type: str) -> str:
        """Generate a page component"""
        return f"""import React from 'react';

export default function {page_name}() {{
  return (
    <div className="min-h-screen bg-gradient-to-br from-blue-50 to-indigo-100">
      <div className="container mx-auto px-4 py-16">
        <h1 className="text-5xl font-bold text-gray-900 mb-8">
          {page_name}
        </h1>
        <p className="text-xl text-gray-600 mb-8">
          Welcome to the {page_name.lower()} page of your {website_type} website.
        </p>
        <div className="bg-white rounded-xl shadow-lg p-8">
          <p className="text-gray-700">
            This is a generated page. You can customize this content to match your needs.
          </p>
        </div>
      </div>
    </div>
  );
}}
"""
    
    async def _generate_main_files(self, src_path: Path, website_type: str) -> int:
        """Generate main App files"""
        files_created = 0
        
        # App.tsx with routing
        app_tsx = """import React from 'react';
import { BrowserRouter, Routes, Route, Link } from 'react-router-dom';
import Home from './pages/Home';
import About from './pages/About';
import Contact from './pages/Contact';

function App() {
  return (
    <BrowserRouter>
      <div className="min-h-screen bg-gray-50">
        <nav className="bg-white shadow-lg">
          <div className="container mx-auto px-4">
            <div className="flex items-center justify-between h-16">
              <div className="flex items-center space-x-8">
                <Link to="/" className="text-xl font-bold text-indigo-600">
                  MyWebsite
                </Link>
                <div className="flex space-x-4">
                  <Link to="/" className="text-gray-700 hover:text-indigo-600">
                    Home
                  </Link>
                  <Link to="/about" className="text-gray-700 hover:text-indigo-600">
                    About
                  </Link>
                  <Link to="/contact" className="text-gray-700 hover:text-indigo-600">
                    Contact
                  </Link>
                </div>
              </div>
            </div>
          </div>
        </nav>
        
        <Routes>
          <Route path="/" element={<Home />} />
          <Route path="/about" element={<About />} />
          <Route path="/contact" element={<Contact />} />
        </Routes>
      </div>
    </BrowserRouter>
  );
}

export default App;
"""
        (src_path / "App.tsx").write_text(app_tsx)
        files_created += 1
        
        # main.tsx
        main_tsx = """import React from 'react';
import ReactDOM from 'react-dom/client';
import App from './App';
import './index.css';

ReactDOM.createRoot(document.getElementById('root')!).render(
  <React.StrictMode>
    <App />
  </React.StrictMode>,
);
"""
        (src_path / "main.tsx").write_text(main_tsx)
        files_created += 1
        
        # index.css with Tailwind
        index_css = """@tailwind base;
@tailwind components;
@tailwind utilities;

body {
  margin: 0;
  font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', 'Roboto', 'Oxygen',
    'Ubuntu', 'Cantarell', 'Fira Sans', 'Droid Sans', 'Helvetica Neue',
    sans-serif;
  -webkit-font-smoothing: antialiased;
  -moz-osx-font-smoothing: grayscale;
}
"""
        (src_path / "index.css").write_text(index_css)
        files_created += 1
        
        return files_created
    
    async def _generate_backend_files(
        self,
        backend_path: Path,
        website_type: str,
        selected_words: List[str]
    ) -> int:
        """Generate backend FastAPI files"""
        files_created = 0
        
        # requirements.txt
        requirements = """fastapi==0.110.0
uvicorn[standard]==0.29.0
sqlalchemy==2.0.25
pydantic==2.6.0
python-dotenv==1.0.0
"""
        (backend_path / "requirements.txt").write_text(requirements)
        files_created += 1
        
        # main.py
        main_py = """from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="Generated Website API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def read_root():
    return {"message": "API is running"}

@app.get("/api/health")
def health_check():
    return {"status": "healthy"}
"""
        (backend_path / "app" / "main.py").write_text(main_py)
        files_created += 1
        
        # __init__.py files
        (backend_path / "app" / "__init__.py").write_text("")
        files_created += 1
        
        return files_created
    
    async def _generate_config_files(
        self,
        project_path: Path,
        website_type: str
    ) -> int:
        """Generate configuration files"""
        files_created = 0
        
        # README.md
        readme = f"""# {website_type.title()} Website

## Generated Website

This is a complete full-stack website generated by Promptless Generator.

## Frontend Setup

```bash
cd frontend
npm install
npm run dev
```

Frontend will run on http://localhost:5173

## Backend Setup

```bash
cd backend
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Backend will run on http://localhost:8000

## Deployment

### Frontend (Vercel)
```bash
cd frontend
npm install
npm run build
vercel deploy
```

### Backend (Railway/Heroku)
```bash
cd backend
# Follow platform-specific deployment steps
```

## Features

- Modern React with TypeScript
- Tailwind CSS styling
- FastAPI backend
- Responsive design
- Production-ready code

## License

MIT
"""
        (project_path / "README.md").write_text(readme)
        files_created += 1
        
        # .gitignore
        gitignore = """# Dependencies
node_modules/
__pycache__/
*.pyc
venv/
env/

# Build
dist/
build/
*.egg-info/

# Environment
.env
.env.local

# IDEs
.vscode/
.idea/
*.swp
*.swo

# OS
.DS_Store
Thumbs.db
"""
        (project_path / ".gitignore").write_text(gitignore)
        files_created += 1
        
        # Tailwind config for frontend
        tailwind_config = """/** @type {import('tailwindcss').Config} */
export default {
  content: [
    "./index.html",
    "./src/**/*.{js,ts,jsx,tsx}",
  ],
  theme: {
    extend: {},
  },
  plugins: [],
}
"""
        (project_path / "frontend" / "tailwind.config.js").write_text(tailwind_config)
        files_created += 1
        
        # PostCSS config
        postcss_config = """export default {
  plugins: {
    tailwindcss: {},
    autoprefixer: {},
  },
}
"""
        (project_path / "frontend" / "postcss.config.js").write_text(postcss_config)
        files_created += 1
        
        # index.html
        index_html = """<!doctype html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <link rel="icon" type="image/svg+xml" href="/vite.svg" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <title>Generated Website</title>
  </head>
  <body>
    <div id="root"></div>
    <script type="module" src="/src/main.tsx"></script>
  </body>
</html>
"""
        (project_path / "frontend" / "index.html").write_text(index_html)
        files_created += 1
        
        return files_created
    
    async def _process_uploaded_files(
        self,
        project_path: Path,
        uploaded_files: List[UploadFile]
    ):
        """Process and save uploaded files"""
        uploads_dir = project_path / "uploads"
        uploads_dir.mkdir(exist_ok=True)
        
        for file in uploaded_files:
            file_path = uploads_dir / file.filename
            with open(file_path, "wb") as f:
                content = await file.read()
                f.write(content)
    
    async def _create_zip(self, project_path: Path) -> Path:
        """Create ZIP file of the generated website"""
        zip_path = self.output_dir / f"{self.generation_id}.zip"
        
        with zipfile.ZipFile(zip_path, 'w', zipfile.ZIP_DEFLATED) as zipf:
            for root, dirs, files in os.walk(project_path):
                for file in files:
                    file_path = Path(root) / file
                    arcname = file_path.relative_to(project_path)
                    zipf.write(file_path, arcname)
        
        return zip_path
