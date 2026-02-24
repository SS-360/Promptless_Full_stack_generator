# ⚡ Quick Start Guide - 5 Minutes to Your First Website

## Prerequisites Checklist

Before starting, make sure you have:
- [ ] Python 3.9+ installed
- [ ] Node.js 18+ installed
- [ ] Ollama installed
- [ ] At least one model downloaded

**Don't have these yet?** See the [full installation guide](INSTALLATION_GUIDE.md).

---

## 5-Minute Setup

### 1. Install Ollama (if not already installed)

**Windows:**
```bash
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

### 2. Download a Model

Choose ONE (we recommend the first one):

```bash
# Best for code (8GB, ~10 min download)
ollama pull qwen2.5-coder:14b

# OR for fastest start (2GB, ~3 min download)
ollama pull llama3.2:3b

# OR strong general purpose (5GB, ~7 min download)
ollama pull llama3.1:8b
```

### 3. Start Ollama

**Open Terminal 1:**
```bash
ollama serve
```

Leave this running! ⚠️

### 4. Setup Backend

**Open Terminal 2:**

**Windows:**
```bash
cd promptless-nextgen-FIXED\backend
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python run.py
```

**macOS/Linux:**
```bash
cd promptless-nextgen-FIXED/backend
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python run.py
```

### 5. Setup Frontend

**Open Terminal 3:**
```bash
cd promptless-nextgen-FIXED/frontend
npm install
npm run dev
```

### 6. Open Browser

Go to: **http://localhost:5173**

---

## First Generation

1. **Select Type**: Choose "E-commerce" or any type
2. **Pick Features**: Click on words like "responsive", "dark-mode", "animations"
3. **Choose Model**: Select your downloaded model (e.g., "Qwen 2.5 Coder 14B")
4. **Generate**: Click the "Generate Website" button
5. **Wait**: Watch the progress (takes 2-5 minutes)
6. **Download**: Get your ZIP file when complete

---

## Windows Users: Even Faster! 🚀

Use the batch files:

1. Double-click `SETUP_WINDOWS.bat` (one time only)
2. Double-click `START_BACKEND.bat`
3. Double-click `START_FRONTEND.bat`
4. Run `ollama serve` in a terminal
5. Open http://localhost:5173

---

## What You Get

Your generated website includes:
- ✅ Complete React frontend with TypeScript
- ✅ FastAPI backend with Python
- ✅ Multiple pages and components
- ✅ Responsive design with Tailwind CSS
- ✅ Modern UI with animations
- ✅ Ready to customize and deploy

---

## Quick Troubleshooting

**"Ollama not running"**
→ Make sure you ran `ollama serve` in a terminal

**"Model not found"**
→ Pull the model first: `ollama pull qwen2.5-coder:14b`

**"Port already in use"**
→ Close other instances or change ports in config files

**Generation failed**
→ Check all 3 terminals are running (Ollama, Backend, Frontend)

---

## Available Models

| Model | Size | Speed | Best For |
|-------|------|-------|----------|
| llama3.2:3b | 2GB | ⚡⚡⚡ | Quick tests |
| llama3.1:8b | 5GB | ⚡⚡ | General use |
| gemma2:9b | 5GB | ⚡⚡ | Balanced |
| qwen2.5-coder:14b | 8GB | ⚡ | Best quality |
| codellama:13b | 7GB | ⚡ | Code focus |

Pull any model with:
```bash
ollama pull <model-name>
```

---

## Need More Help?

- **Full Setup**: See [INSTALLATION_GUIDE.md](INSTALLATION_GUIDE.md)
- **Complete Docs**: See [README.md](README.md)
- **Ollama Docs**: https://ollama.ai/docs

---

**You're ready!** Start generating amazing websites! 🎉
