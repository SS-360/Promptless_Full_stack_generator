# 🤝 Contributing to Promptless Website Generator

Thank you for your interest in contributing! This document provides guidelines for contributing to the project.

## 📋 Table of Contents

1. [Code of Conduct](#code-of-conduct)
2. [How Can I Contribute?](#how-can-i-contribute)
3. [Development Setup](#development-setup)
4. [Making Changes](#making-changes)
5. [Submitting Changes](#submitting-changes)
6. [Style Guidelines](#style-guidelines)

---

## Code of Conduct

- Be respectful and inclusive
- Welcome newcomers
- Focus on constructive feedback
- Help others learn and grow

---

## How Can I Contribute?

### 🐛 Reporting Bugs

**Before submitting:**
- Check if the bug was already reported
- Test with the latest version
- Verify it's not a local environment issue

**Bug Report Should Include:**
```markdown
**Environment:**
- OS: [e.g., Windows 11, macOS 14, Ubuntu 22.04]
- Python: [version from `python --version`]
- Node.js: [version from `node --version`]
- Ollama: [version from `ollama --version`]
- Model: [e.g., qwen2.5-coder:14b]

**Steps to Reproduce:**
1. Step one
2. Step two
3. ...

**Expected Behavior:**
What should happen

**Actual Behavior:**
What actually happened

**Error Messages:**
```
Paste error messages here
```

**Additional Context:**
Any other relevant information
```

### 💡 Suggesting Features

**Feature Request Should Include:**
- Clear description of the feature
- Use case / problem it solves
- Example of how it would work
- Any potential drawbacks

### 📝 Improving Documentation

Documentation improvements are always welcome:
- Fix typos or unclear explanations
- Add examples
- Improve installation instructions
- Translate to other languages

### 💻 Code Contributions

See sections below for development setup and workflow.

---

## Development Setup

### 1. Fork and Clone

```bash
# Fork the repository on GitHub, then:
git clone https://github.com/YOUR-USERNAME/promptless-nextgen.git
cd promptless-nextgen
```

### 2. Backend Setup

```bash
cd backend
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### 3. Frontend Setup

```bash
cd frontend
npm install
```

### 4. Install Ollama & Models

```bash
# Install Ollama (if not already)
# See INSTALLATION_GUIDE.md

# Pull test model
ollama pull llama3.2:3b
```

### 5. Create Development Branch

```bash
git checkout -b feature/your-feature-name
# or
git checkout -b fix/bug-description
```

---

## Making Changes

### Project Structure

```
promptless-nextgen/
├── backend/
│   ├── app/
│   │   ├── api/v1/          # API endpoints
│   │   │   ├── generation.py
│   │   │   ├── ollama.py
│   │   │   └── wordpile.py
│   │   ├── core/            # Configuration
│   │   │   └── config.py
│   │   ├── schemas/         # Pydantic models
│   │   │   └── generation.py
│   │   └── services/
│   │       ├── generation/  # Website generation logic
│   │       ├── llm/         # LLM integration
│   │       └── prompt/      # Prompt management
│   ├── requirements.txt
│   └── run.py
└── frontend/
    ├── src/
    │   ├── components/      # Reusable components
    │   ├── pages/           # Page components
    │   │   ├── Generator.tsx
    │   │   └── Results.tsx
    │   └── services/        # API client
    │       └── api.ts
    └── package.json
```

### Backend Development

**Running backend with auto-reload:**
```bash
cd backend
source venv/bin/activate
python run.py
```

The server will automatically reload on code changes.

**API Documentation:**
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

**Adding a new endpoint:**
```python
# backend/app/api/v1/your_endpoint.py
from fastapi import APIRouter

router = APIRouter()

@router.get("/your-route")
async def your_function():
    return {"message": "Hello"}
```

Then register in `backend/app/main.py`:
```python
from app.api.v1 import generation, wordpile, ollama, your_endpoint

app.include_router(your_endpoint.router, prefix="/api/v1", tags=["your_tag"])
```

### Frontend Development

**Running frontend:**
```bash
cd frontend
npm run dev
```

The app will automatically reload on code changes.

**Adding a new component:**
```typescript
// frontend/src/components/YourComponent.tsx
import React from 'react';

export default function YourComponent() {
  return (
    <div>Your component</div>
  );
}
```

**Making API calls:**
```typescript
import api from '../services/api';

const response = await api.get('/your-endpoint');
```

### Testing Your Changes

**Backend:**
```bash
# Start Ollama
ollama serve

# Start backend
cd backend
source venv/bin/activate
python run.py

# Test endpoints
curl http://localhost:8000/health
curl http://localhost:8000/api/v1/ollama/status
```

**Frontend:**
```bash
# Start frontend
cd frontend
npm run dev

# Open browser
# Visit http://localhost:5173
```

**Full Integration Test:**
1. Start Ollama, Backend, and Frontend
2. Open http://localhost:5173
3. Select a website type
4. Pick features
5. Generate a test website
6. Verify download works

---

## Submitting Changes

### 1. Commit Your Changes

Use clear, descriptive commit messages:

```bash
# Good commit messages
git commit -m "Add support for Llama 3.3 model"
git commit -m "Fix memory leak in generation service"
git commit -m "Update installation guide with GPU instructions"

# Bad commit messages
git commit -m "fix bug"
git commit -m "update"
git commit -m "changes"
```

### 2. Push to Your Fork

```bash
git push origin feature/your-feature-name
```

### 3. Create Pull Request

**Pull Request Should Include:**
- Clear description of changes
- Why the change is needed
- Testing performed
- Screenshots (if UI changes)
- Breaking changes (if any)

**PR Template:**
```markdown
## Description
Brief description of changes

## Type of Change
- [ ] Bug fix
- [ ] New feature
- [ ] Documentation update
- [ ] Performance improvement

## Testing
How did you test this?

## Screenshots (if applicable)
Add screenshots here

## Checklist
- [ ] Code follows style guidelines
- [ ] Self-reviewed the code
- [ ] Commented complex code
- [ ] Updated documentation
- [ ] No breaking changes (or documented)
- [ ] Tested locally
```

---

## Style Guidelines

### Python (Backend)

**Follow PEP 8:**
```python
# Use snake_case for functions and variables
def generate_website(website_type: str) -> dict:
    pass

# Use PascalCase for classes
class WebsiteGenerator:
    pass

# Add type hints
def process_data(items: List[str]) -> Dict[str, Any]:
    pass

# Use docstrings
async def generate_text(self, prompt: str) -> str:
    """
    Generate text using LLM.
    
    Args:
        prompt: The input prompt
        
    Returns:
        Generated text
    """
    pass
```

**Async/Await:**
```python
# Use async for I/O operations
async def fetch_data():
    async with httpx.AsyncClient() as client:
        response = await client.get(url)
        return response.json()
```

### TypeScript/React (Frontend)

**Use functional components:**
```typescript
export default function Component() {
  const [state, setState] = useState<string>('');
  
  return <div>{state}</div>;
}
```

**Use TypeScript types:**
```typescript
interface Props {
  title: string;
  count: number;
}

export default function Component({ title, count }: Props) {
  return <div>{title}: {count}</div>;
}
```

**Use Tailwind CSS:**
```typescript
// Prefer Tailwind classes
<div className="flex items-center space-x-4 p-4">
  <span className="text-cyan-400">Text</span>
</div>

// Avoid inline styles
// <div style={{display: 'flex'}}>
```

### General Guidelines

**File Organization:**
- One component per file
- Related files grouped in folders
- Clear, descriptive file names

**Comments:**
```python
# Good: Explain WHY, not WHAT
# Retry connection because Ollama may be starting up
await asyncio.sleep(1)

# Bad: Obvious comment
# Sleep for 1 second
await asyncio.sleep(1)
```

**Error Handling:**
```python
# Always handle errors
try:
    result = await generate_website()
except Exception as e:
    logger.error(f"Generation failed: {e}")
    raise HTTPException(status_code=500, detail=str(e))
```

---

## Areas Needing Help

### High Priority
- [ ] Add support for custom models
- [ ] Implement model fine-tuning
- [ ] Add generation templates
- [ ] Improve error messages
- [ ] Add progress indicators

### Medium Priority
- [ ] Add more website types
- [ ] Improve generated code quality
- [ ] Add user preferences
- [ ] Docker support
- [ ] CI/CD pipeline

### Good First Issues
- [ ] Fix typos in documentation
- [ ] Add more examples
- [ ] Improve batch file messages
- [ ] Add keyboard shortcuts
- [ ] Improve loading states

---

## Questions?

- Check existing issues and discussions
- Read documentation thoroughly
- Ask in discussions if unsure
- Be patient and respectful

---

## License

By contributing, you agree that your contributions will be licensed under the MIT License.

---

**Thank you for contributing!** Every contribution, no matter how small, helps make this project better. 🙏
