# 🚀 QUICK START GUIDE - Promptless Enhanced Edition

Get up and running in under 5 minutes!

---

## Prerequisites Checklist ✅

Before starting, make sure you have:

- [ ] **Python 3.9+** installed
  ```bash
  python --version
  ```

- [ ] **Node.js 18+** installed
  ```bash
  node --version
  ```

- [ ] **npm or yarn** installed
  ```bash
  npm --version
  ```

- [ ] **Local LLM OR OpenAI API key**
  - Option A: Ollama installed (recommended for local)
  - Option B: LM Studio installed
  - Option C: OpenAI API key

---

## Installation (5 minutes) 📦

### Step 1: Navigate to Project
```bash
cd promptless-enhanced-complete
```

### Step 2: Install Backend Dependencies (2 min)
```bash
cd backend
pip install -r requirements.txt
cd ..
```

### Step 3: Install Frontend Dependencies (2 min)
```bash
cd frontend
npm install
cd ..
```

### Step 4: Configure Environment (1 min)
```bash
# Copy example environment file
cp .env.example .env

# Edit .env with your settings
nano .env  # or use any text editor
```

**Minimal .env Configuration:**
```bash
# For Ollama (Local - Recommended)
LLM_SERVICE=ollama
OLLAMA_BASE_URL=http://localhost:11434
DEFAULT_MODEL=llama3

# OR for OpenAI (Cloud)
LLM_SERVICE=openai
OPENAI_API_KEY=sk-your-api-key-here
DEFAULT_MODEL=gpt-3.5-turbo
```

---

## Starting the Application (30 seconds) 🏃‍♂️

### Option 1: Quick Start (Recommended)
```bash
# Terminal 1 - Backend
cd backend
uvicorn app.main:app --reload

# Terminal 2 - Frontend (in a new terminal)
cd frontend
npm run dev
```

### Option 2: Using Docker
```bash
docker-compose up
```

### Option 3: Using Makefile
```bash
make dev
```

---

## First Website Generation (2 minutes) 🎨

### Step 1: Open Frontend
Navigate to: **http://localhost:5173**

### Step 2: Fill Out Form
1. **Website Type:** Choose "Portfolio"
2. **Features:** Select 3-5 features:
   - ✓ Responsive
   - ✓ Gallery
   - ✓ Contact Form
   - ✓ Testimonials
   - ✓ Modern Design

3. **Expectations:** (Optional)
   ```
   Clean, minimalist design with blue color scheme
   ```

4. **Model:** `llama3` (or `gpt-3.5-turbo` if using OpenAI)

### Step 3: Generate!
Click "Generate Website" button

Wait 2-3 minutes ⏳

### Step 4: Download & Extract
1. Download the generated ZIP file
2. Extract to your desired location
3. Navigate to the extracted folder

### Step 5: Run Generated Website
```bash
# Install dependencies
cd frontend && npm install

# Start development server
npm run dev
```

Open **http://localhost:5173** and see your AI-generated website! 🎉

---

## What You Get 📦

Your generated website includes:

### Frontend (35-45 files)
- ✅ 20-25 React Components
- ✅ 12-15 Pages
- ✅ 3 Custom Hooks
- ✅ 4 Utility Files
- ✅ TypeScript Types
- ✅ Full Tailwind CSS Setup

### Backend (8-12 files)
- ✅ FastAPI Application
- ✅ API Routes
- ✅ Request/Response Models
- ✅ Configuration System
- ✅ Middleware

### DevOps (8-10 files)
- ✅ Docker Setup
- ✅ Docker Compose
- ✅ Environment Configuration
- ✅ Makefile Commands
- ✅ Deployment Configs

**Total: 65-80+ files ready to use!**

---

## Verify Installation ✔️

### Check Backend
```bash
curl http://localhost:8000/health
# Should return: {"status": "healthy"}
```

### Check Frontend
Navigate to: http://localhost:5173
- Should see the website generator interface

### Check API Docs
Navigate to: http://localhost:8000/docs
- Should see Swagger UI with API endpoints

---

## Common Quick Fixes 🔧

### Backend Port Already in Use
```bash
# Find process using port 8000
lsof -i :8000

# Kill the process
kill -9 <PID>

# Or use different port
uvicorn app.main:app --reload --port 8001
```

### Frontend Port Already in Use
```bash
# Frontend will auto-suggest port 5174
# Or specify manually:
npm run dev -- --port 3000
```

### Ollama Not Running
```bash
# Start Ollama
ollama serve

# Pull model if needed
ollama pull llama3
```

### LLM Generation Fails
1. Check Ollama is running: `ollama list`
2. Check API key is valid (if using OpenAI)
3. Check backend logs for errors
4. Try with a smaller model first

### Dependencies Failed to Install
```bash
# Python dependencies
pip install --upgrade pip
pip install -r requirements.txt --no-cache-dir

# Node dependencies
rm -rf node_modules package-lock.json
npm install
```

---

## Next Steps 🎯

Now that you're up and running:

1. **Generate More Websites**
   - Try different website types
   - Experiment with different features
   - Upload custom logos/images

2. **Customize Generated Output**
   - Modify components
   - Add custom pages
   - Adjust styling

3. **Deploy Your Website**
   - Use Docker deployment
   - Deploy to Vercel/Netlify
   - Set up on VPS

4. **Explore Documentation**
   - Read README_ENHANCED.md for full features
   - Check CHANGELOG_ENHANCED.md for what's new
   - Review code examples

---

## Quick Commands Reference 📝

### Development
```bash
# Backend
cd backend
uvicorn app.main:app --reload

# Frontend
cd frontend
npm run dev

# Both with Docker
docker-compose up
```

### Building
```bash
# Frontend build
cd frontend
npm run build

# Preview build
npm run preview
```

### Testing Generation
```bash
# Test API directly
curl -X POST http://localhost:8000/api/generate \
  -H "Content-Type: application/json" \
  -d '{
    "website_type": "portfolio",
    "selected_words": ["responsive", "gallery"],
    "expectations": "Modern design",
    "model": "llama3"
  }'
```

### Cleanup
```bash
# Clean frontend
cd frontend
rm -rf node_modules dist

# Clean backend
cd backend
find . -type d -name __pycache__ -exec rm -rf {} +

# Or use Makefile
make clean
```

---

## Getting Help 🆘

### Check Logs
```bash
# Backend logs
tail -f backend/logs/app.log

# Docker logs
docker-compose logs -f backend
docker-compose logs -f frontend
```

### Verify Setup
```bash
# Check Python packages
pip list

# Check Node packages
npm list --depth=0

# Check Ollama models
ollama list

# Check ports
lsof -i :8000
lsof -i :5173
```

### Common Issues & Solutions

**Issue:** "Module not found"
- **Solution:** `pip install -r requirements.txt` or `npm install`

**Issue:** "Port already in use"
- **Solution:** Change port in command or kill existing process

**Issue:** "LLM connection failed"
- **Solution:** Check Ollama is running or API key is valid

**Issue:** "Generation takes too long"
- **Solution:** Use smaller model (llama3 instead of llama3:70b)

**Issue:** "Frontend can't connect to backend"
- **Solution:** Check VITE_API_URL in .env matches backend URL

---

## Tips for Best Results 💡

### Choosing Website Type
- **Portfolio:** Best for showcasing work
- **E-commerce:** Generates shop features
- **Blog:** Creates blog structure
- **Corporate:** Professional business site
- **Landing Page:** Single focused page

### Selecting Features
- Pick 3-7 features for best results
- More features = more components generated
- Essential: "responsive", "contact form"

### Writing Expectations
Good examples:
- ✅ "Modern design with blue color scheme"
- ✅ "Minimalist, clean, professional"
- ✅ "Bold, colorful, creative"

Avoid:
- ❌ Too vague: "Make it look good"
- ❌ Too detailed: "Use exactly #1E40AF with 24px..."

### Model Selection
- **llama3:** Fast, good quality (recommended)
- **llama3:70b:** Slower, better quality
- **gpt-3.5-turbo:** Fast, requires API key
- **gpt-4:** Best quality, requires API key, slower

---

## Keyboard Shortcuts ⌨️

### In Terminal
- `Ctrl + C` - Stop server
- `Ctrl + Z` - Suspend process
- `Ctrl + D` - Exit terminal

### In Browser (Frontend)
- `Ctrl/Cmd + Shift + R` - Hard refresh
- `F12` - Open developer tools
- `Ctrl/Cmd + K` - Clear console

---

## Success Checklist ✨

After following this guide, you should have:

- [ ] Backend running on http://localhost:8000
- [ ] Frontend running on http://localhost:5173
- [ ] Successfully generated your first website
- [ ] Downloaded and extracted the ZIP
- [ ] Ran the generated website locally
- [ ] Seen 65-80+ files in generated output

**Congratulations! You're now ready to generate production-ready websites with AI! 🎉**

---

## Quick Links 🔗

- **Frontend:** http://localhost:5173
- **Backend API:** http://localhost:8000
- **API Docs:** http://localhost:8000/docs
- **Full Documentation:** README_ENHANCED.md
- **Changelog:** CHANGELOG_ENHANCED.md

---

**Need more help?** Check README_ENHANCED.md or open an issue!

**Happy Generating! 🚀**
