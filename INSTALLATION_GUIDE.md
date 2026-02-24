# 📖 Complete Installation Guide - Promptless Website Generator

This guide will walk you through every step of setting up the Promptless Website Generator with local LLM support.

## Table of Contents
1. [System Requirements](#system-requirements)
2. [Installing Prerequisites](#installing-prerequisites)
3. [Installing Ollama](#installing-ollama)
4. [Downloading Models](#downloading-models)
5. [Project Setup](#project-setup)
6. [Running the Application](#running-the-application)
7. [Troubleshooting](#troubleshooting)

---

## System Requirements

### Minimum Requirements
- **CPU**: 4 cores (Intel i5/AMD Ryzen 5 or better)
- **RAM**: 8GB (16GB recommended)
- **Storage**: 10GB free space (20GB for multiple models)
- **OS**: 
  - Windows 10/11 (64-bit)
  - macOS 10.15 (Catalina) or later
  - Ubuntu 20.04 or later
- **Internet**: Required for initial setup and model downloads

### Recommended for Best Performance
- **CPU**: 8+ cores
- **RAM**: 16GB or more
- **GPU**: NVIDIA/AMD with 8GB+ VRAM (optional but significantly faster)
- **Storage**: SSD with 20GB+ free space

---

## Installing Prerequisites

### 1. Python 3.9+

#### Windows
1. Download from https://www.python.org/downloads/
2. Run the installer
3. ⚠️ **IMPORTANT**: Check "Add Python to PATH" during installation
4. Verify installation:
   ```bash
   python --version
   ```

#### macOS
```bash
# Using Homebrew (recommended)
brew install python@3.11

# Or download from python.org
```

#### Linux (Ubuntu/Debian)
```bash
sudo apt update
sudo apt install python3.11 python3.11-venv python3-pip
```

### 2. Node.js 18+

#### Windows
1. Download from https://nodejs.org/
2. Run the installer (LTS version recommended)
3. Verify installation:
   ```bash
   node --version
   npm --version
   ```

#### macOS
```bash
# Using Homebrew
brew install node@18
```

#### Linux (Ubuntu/Debian)
```bash
# Using NodeSource repository
curl -fsSL https://deb.nodesource.com/setup_18.x | sudo -E bash -
sudo apt-get install -y nodejs
```

---

## Installing Ollama

Ollama is required to run local LLM models on your machine.

### Windows

**Option 1: Using the installer (Recommended)**
1. Go to https://ollama.ai/download
2. Download the Windows installer
3. Run the installer
4. Ollama will start automatically

**Option 2: Using Windows Package Manager**
```bash
winget install Ollama.Ollama
```

### macOS

```bash
# Using Homebrew (recommended)
brew install ollama

# Or download from https://ollama.ai/download
```

### Linux

```bash
# One-line installation
curl -fsSL https://ollama.ai/install.sh | sh

# Start Ollama service
sudo systemctl start ollama
sudo systemctl enable ollama  # Enable on boot
```

### Verify Ollama Installation

After installation, verify Ollama is working:

```bash
# Check version
ollama --version

# This should start the Ollama server
ollama serve
```

You should see output like:
```
Ollama is running on http://127.0.0.1:11434
```

⚠️ **Keep this terminal window open** - Ollama needs to run continuously.

---

## Downloading Models

With Ollama running, open a **NEW terminal** and download your preferred models.

### Recommended: Qwen 2.5 Coder (Best for Code Generation)

```bash
ollama pull qwen2.5-coder:14b
```

This will download approximately 8GB. The download may take 10-30 minutes depending on your internet speed.

### Additional Models (Optional)

**Fast & Efficient (2GB):**
```bash
ollama pull llama3.2:3b
```

**Strong General Purpose (5GB):**
```bash
ollama pull llama3.1:8b
```

**Balanced Performance (5GB):**
```bash
ollama pull gemma2:9b
```

**Specialized for Coding (7GB):**
```bash
ollama pull codellama:13b
```

### Verify Models Are Downloaded

```bash
ollama list
```

You should see your downloaded models listed.

---

## Project Setup

### Step 1: Extract the Project

Extract the `promptless-nextgen-FIXED.zip` file to a location of your choice.

### Step 2: Backend Setup

**Windows:**
```bash
cd promptless-nextgen-FIXED\backend

# Create virtual environment
python -m venv venv

# Activate virtual environment
venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

**macOS/Linux:**
```bash
cd promptless-nextgen-FIXED/backend

# Create virtual environment
python3 -m venv venv

# Activate virtual environment
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### Step 3: Frontend Setup

Open a **NEW terminal** (keep the backend terminal open):

**All Platforms:**
```bash
cd promptless-nextgen-FIXED/frontend

# Install dependencies
npm install
```

This will download all Node.js packages (may take a few minutes).

### Step 4: Configure Environment (Optional)

Create a `.env` file in the `backend` directory if you want to use API models:

**backend/.env:**
```bash
# Optional: For Claude API
ANTHROPIC_API_KEY=sk-ant-your-key-here

# Optional: For GPT-4 API
OPENAI_API_KEY=sk-your-key-here

# Optional: Custom Ollama URL (only if Ollama is on a different machine)
OLLAMA_BASE_URL=http://localhost:11434

# Optional: Set default model
DEFAULT_MODEL=qwen2.5-coder:14b
```

⚠️ **Note**: This file is optional. The application works perfectly with just Ollama (no API keys needed).

---

## Running the Application

You need **3 terminal windows** running simultaneously:

### Terminal 1: Ollama Server

```bash
ollama serve
```

Keep this running in the background.

### Terminal 2: Backend Server

**Windows:**
```bash
cd promptless-nextgen-FIXED\backend
venv\Scripts\activate
python run.py
```

**macOS/Linux:**
```bash
cd promptless-nextgen-FIXED/backend
source venv/bin/activate
python run.py
```

You should see:
```
INFO:     Uvicorn running on http://127.0.0.1:8000
```

### Terminal 3: Frontend Development Server

**All Platforms:**
```bash
cd promptless-nextgen-FIXED/frontend
npm run dev
```

You should see:
```
  VITE ready in XXX ms
  ➜  Local:   http://localhost:5173/
```

### Open the Application

Open your browser and go to: **http://localhost:5173**

---

## Using Batch Files (Windows Only)

For easier management on Windows, use the provided batch files:

1. **SETUP_WINDOWS.bat** - One-time setup (installs dependencies)
2. **START_BACKEND.bat** - Starts the backend server
3. **START_FRONTEND.bat** - Starts the frontend server

**Usage:**
1. Double-click `SETUP_WINDOWS.bat` once
2. Double-click `START_BACKEND.bat` to start backend
3. Double-click `START_FRONTEND.bat` to start frontend
4. Don't forget to run `ollama serve` in a separate terminal

---

## Troubleshooting

### Issue: "Python not found"
**Solution:** 
- Reinstall Python and check "Add to PATH"
- Restart your terminal after installation
- Try using `python3` instead of `python`

### Issue: "Ollama not running"
**Solution:**
- Make sure you ran `ollama serve` in a terminal
- Check if port 11434 is available: `netstat -an | findstr 11434` (Windows) or `lsof -i :11434` (Mac/Linux)
- Restart Ollama: Close terminal and run `ollama serve` again

### Issue: "Model not found"
**Solution:**
- Pull the model first: `ollama pull qwen2.5-coder:14b`
- Verify models: `ollama list`
- Make sure Ollama is running

### Issue: "Port 8000 already in use" (Backend)
**Solution:**
- Find and kill the process using port 8000
- Or change the port in `backend/app/core/config.py`

### Issue: "Port 5173 already in use" (Frontend)
**Solution:**
- Change the port in `frontend/vite.config.ts`
- Or kill the process: `lsof -ti:5173 | xargs kill` (Mac/Linux)

### Issue: Out of memory during generation
**Solution:**
- Use a smaller model (llama3.2:3b uses only 2GB)
- Close other applications
- Restart Ollama

### Issue: Generation is very slow
**Solution:**
- Use a GPU if available (Ollama will auto-detect)
- Switch to a faster model
- Reduce the number of selected features

### Issue: "Module not found" errors
**Solution:**
- Make sure virtual environment is activated
- Reinstall dependencies: `pip install -r requirements.txt`
- Check Python version: `python --version` (must be 3.9+)

### Issue: Frontend not loading
**Solution:**
- Make sure backend is running on port 8000
- Check browser console for errors (F12)
- Clear browser cache and reload
- Verify API URL in `frontend/src/services/api.ts`

### Issue: Models downloading slowly
**Solution:**
- This is normal - models are large files
- Ensure stable internet connection
- Models download once and are cached locally

---

## Testing Your Installation

1. **Check Ollama:**
   ```bash
   ollama list
   ```
   Should show your downloaded models.

2. **Check Backend API:**
   Open: http://localhost:8000/docs
   Should show the FastAPI documentation.

3. **Check Frontend:**
   Open: http://localhost:5173
   Should show the application UI.

4. **Test Generation:**
   - Select a website type
   - Choose some features
   - Select a local model
   - Click Generate
   - Wait for completion
   - Download the generated website

---

## Next Steps

- Read the main README.md for usage instructions
- Experiment with different models
- Try generating different types of websites
- Customize the generated websites

---

## Getting Help

If you encounter issues not covered here:

1. Check the main README.md
2. Review Ollama documentation: https://ollama.ai/docs
3. Check FastAPI documentation: https://fastapi.tiangolo.com
4. Check React + Vite documentation: https://vitejs.dev

---

**Congratulations!** You're all set up and ready to generate websites! 🚀
