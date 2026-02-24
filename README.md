# 🚀 Promptless Full-Stack Website Generator - LOCAL LLM EDITION

## ✨ Features

- 🤖 **Local LLM Support** - Run completely offline with Ollama
- 🌑 **Dark Techy Design** - Professional UI with neon accents
- ⚡ **Multiple Models** - Llama 3.1 8B, Llama 3.2 3B, Qwen 2.5, Gemma 2 9B
- 🚫 **No Prompts Required** - Just select features
- 🎨 **Modern UI** - Glassmorphism, gradients, animations
- 🏗️ **Full-Stack** - React + TypeScript + FastAPI
- 📦 **Production Ready** - Deploy anywhere
- 🔒 **Privacy First** - All processing can be done locally

## 🤖 Supported Models

### Local Models (via Ollama - FREE)
- **Qwen 2.5 Coder 14B** - Best for code generation (~8GB)
- **Llama 3.1 8B** - Strong general purpose (~5GB)
- **Llama 3.2 3B** - Fast & efficient (~2GB)
- **Gemma 2 9B** - Balanced performance (~5GB)
- **Code Llama 13B** - Specialized for coding (~7GB)

### API Models (Optional - Paid)
- **Claude Sonnet 4** - Most capable (requires Anthropic API key)
- **GPT-4** - Creative & versatile (requires OpenAI API key)

## 📋 Prerequisites

### Required
1. **Python 3.9+**: https://www.python.org/downloads/
2. **Node.js 18+**: https://nodejs.org/
3. **Ollama** (for local models): https://ollama.ai/download

### Optional
- Anthropic API key (for Claude)
- OpenAI API key (for GPT-4)

## 🚀 Quick Start

### Step 1: Install Ollama (for local models)

**Windows:**
```bash
# Download and install from: https://ollama.ai/download
# Or use winget:
winget install Ollama.Ollama
```

**macOS:**
```bash
brew install ollama
```

**Linux:**
```bash
curl -fsSL https://ollama.ai/install.sh | sh
```

### Step 2: Pull Your Preferred Model

Choose one or more models to download:

```bash
# Recommended: Best for code generation
ollama pull qwen2.5-coder:14b

# Alternative: Fast and efficient
ollama pull llama3.2:3b

# Alternative: Strong general purpose
ollama pull llama3.1:8b

# Alternative: Balanced performance
ollama pull gemma2:9b

# Alternative: Specialized for coding
ollama pull codellama:13b
```

### Step 3: Start Ollama Server

```bash
ollama serve
```

Keep this terminal window open. Ollama will run on `http://localhost:11434`

### Step 4: Setup Project

**Windows:**
1. Extract the ZIP file
2. Double-click `SETUP_WINDOWS.bat`
3. (Optional) Create `backend\.env` file for API models:
   ```
   ANTHROPIC_API_KEY=sk-ant-your-key-here
   OPENAI_API_KEY=sk-your-key-here
   OLLAMA_BASE_URL=http://localhost:11434
   ```

**macOS/Linux:**
```bash
# Backend setup
cd backend
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt

# Frontend setup
cd ../frontend
npm install
```

### Step 5: Start the Application

**Option A: Using Batch Files (Windows)**
1. Double-click `START_BACKEND.bat`
2. Double-click `START_FRONTEND.bat`

**Option B: Manual Start**

Terminal 1 - Backend:
```bash
cd backend
source venv/bin/activate  # On Windows: venv\Scripts\activate
python run.py
```

Terminal 2 - Frontend:
```bash
cd frontend
npm run dev
```

### Step 6: Open Application

Open your browser and navigate to: **http://localhost:5173**

## 🎯 How to Use

1. **Select Website Type** - Choose from e-commerce, blog, portfolio, SaaS, etc.
2. **Pick Features** - Select from the word pile (no typing needed!)
3. **Choose Model** - Select your preferred local LLM or API model
4. **Upload Assets** (Optional) - Add logo, images, content files
5. **Generate** - Click generate and wait
6. **Download** - Get your complete website as a ZIP file

## 🏗️ Project Structure

```
promptless-nextgen/
├── backend/
│   ├── app/
│   │   ├── api/v1/          # API endpoints
│   │   ├── core/            # Configuration
│   │   ├── schemas/         # Pydantic models
│   │   └── services/
│   │       ├── generation/  # Website generation logic
│   │       └── llm/         # LLM integration (Ollama + APIs)
│   ├── requirements.txt
│   └── run.py
├── frontend/
│   ├── src/
│   │   ├── pages/           # React pages
│   │   ├── components/      # React components
│   │   └── services/        # API client
│   ├── package.json
│   └── vite.config.ts
└── generated_sites/         # Output directory
```

## ⚙️ Configuration

### Environment Variables (backend/.env)

```bash
# Optional: For API models
ANTHROPIC_API_KEY=sk-ant-your-key-here
OPENAI_API_KEY=sk-your-key-here

# Optional: Custom Ollama URL
OLLAMA_BASE_URL=http://localhost:11434

# Optional: Default model
DEFAULT_MODEL=qwen2.5-coder:14b
```

## 🔧 Troubleshooting

### "Ollama not running" error
**Solution:** Make sure Ollama is running with `ollama serve`

### Model not found
**Solution:** Pull the model first: `ollama pull qwen2.5-coder:14b`

### Out of memory
**Solution:** Use a smaller model like `llama3.2:3b` or close other applications

### Slow generation
**Solution:** 
- Use a GPU if available
- Switch to a smaller/faster model
- Reduce the number of features selected

### Port already in use
**Solution:**
- Backend (8000): Change port in `backend/app/core/config.py`
- Frontend (5173): Change port in `frontend/vite.config.ts`

## 📊 Model Comparison

| Model | Size | Speed | Quality | Best For |
|-------|------|-------|---------|----------|
| Llama 3.2 3B | ~2GB | ⚡⚡⚡ | ⭐⭐⭐ | Quick iterations |
| Llama 3.1 8B | ~5GB | ⚡⚡ | ⭐⭐⭐⭐ | General purpose |
| Gemma 2 9B | ~5GB | ⚡⚡ | ⭐⭐⭐⭐ | Balanced |
| Qwen 2.5 Coder 14B | ~8GB | ⚡ | ⭐⭐⭐⭐⭐ | Code generation |
| Code Llama 13B | ~7GB | ⚡ | ⭐⭐⭐⭐ | Coding tasks |
| Claude Sonnet 4 | API | ⚡⚡⚡ | ⭐⭐⭐⭐⭐ | Best quality (paid) |
| GPT-4 | API | ⚡⚡⚡ | ⭐⭐⭐⭐⭐ | Creative (paid) |

## 💻 System Requirements

### Minimum
- CPU: 4 cores
- RAM: 8GB
- Disk: 10GB free space
- OS: Windows 10/11, macOS 10.15+, Ubuntu 20.04+

### Recommended
- CPU: 8+ cores
- RAM: 16GB+
- GPU: NVIDIA/AMD with 8GB+ VRAM (optional, speeds up generation)
- Disk: 20GB+ free space (for multiple models)

## 🌐 API Endpoints

### Generation
- `POST /api/v1/generate/start` - Start website generation
- `GET /api/v1/generate/{id}/status` - Check generation status
- `GET /api/v1/generate/{id}/download` - Download generated website
- `DELETE /api/v1/generate/{id}` - Delete generation

### Ollama Management
- `GET /api/v1/ollama/status` - Check Ollama status
- `GET /api/v1/ollama/models` - List available models
- `POST /api/v1/ollama/pull/{model}` - Pull a new model
- `GET /api/v1/models/info` - Get all supported models info

### Word Pile
- `GET /api/v1/wordpile/{type}` - Get feature words for a website type

## 🎨 UI Features

- Pure black background (#000000)
- Cyan/purple neon accents
- Animated gradient effects
- Glassmorphism cards
- Real-time generation progress
- Model selection with availability status
- Responsive design (mobile-friendly)

## 📝 License

MIT License - Free for personal and commercial use

## 🙏 Credits

- Built with React, TypeScript, FastAPI, and Python
- Powered by Ollama for local LLM inference
- UI inspired by modern tech aesthetics
- Icons by Lucide React

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 📧 Support

For issues and questions:
1. Check the Troubleshooting section
2. Review Ollama documentation: https://ollama.ai/docs
3. Open an issue on GitHub

## 🚀 What's New in This Version

- ✅ Full local LLM support with Ollama
- ✅ Support for Llama 3.1 8B, Llama 3.2 3B
- ✅ Support for Qwen 2.5 Coder 14B
- ✅ Support for Gemma 2 9B
- ✅ Privacy-first: all processing can be done offline
- ✅ No API keys required for local models
- ✅ Real-time model availability checking
- ✅ Comprehensive error handling
- ✅ Professional documentation

---

Built for developers who value privacy, speed, and control 🚀
