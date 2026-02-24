# ❓ Frequently Asked Questions (FAQ)

## General Questions

### What is Promptless Website Generator?

Promptless is a tool that generates complete full-stack websites (React frontend + FastAPI backend) without requiring you to write detailed prompts. You simply select features from a visual "word pile" and the AI generates everything for you.

### Do I need to pay for API access?

**No!** With local LLM support via Ollama, you can generate websites completely free and offline. API models (Claude, GPT-4) are optional and only for those who want the highest quality results.

### What makes this different from other AI code generators?

1. **No prompts required** - Just click features
2. **Runs locally** - Complete privacy, no API costs
3. **Full-stack output** - Frontend + Backend + deployment ready
4. **Multiple models** - Choose based on your needs/hardware
5. **Dark techy UI** - Professional, modern interface

---

## Installation & Setup

### Do I need a powerful computer?

**Minimum:**
- Any modern laptop with 8GB RAM
- Will work with Llama 3.2 3B model

**Recommended:**
- Desktop or laptop with 16GB RAM
- Can use any model comfortably

**Best Experience:**
- 16GB+ RAM and a dedicated GPU
- Fastest generation with large models

### How long does setup take?

**First time:**
- Installing prerequisites: 10-15 minutes
- Downloading a model: 3-30 minutes (depends on model size)
- Project setup: 5 minutes
- **Total: 20-50 minutes**

**After first setup:**
- Just start 3 terminals and open browser: **< 1 minute**

### Which model should I download first?

**For beginners:** Llama 3.2 3B
- Smallest (2GB)
- Fastest download (~3 minutes)
- Good enough for learning

**For production:** Qwen 2.5 Coder 14B
- Best quality
- Worth the 8GB download
- Professional results

See [MODELS.md](MODELS.md) for detailed comparison.

### Can I use this without Ollama?

Not for local models. However, you can:
1. Use API models (Claude/GPT-4) with just API keys
2. Install Ollama - it's free and easy

We **strongly recommend** Ollama for the best experience.

---

## Usage Questions

### What types of websites can I generate?

Currently supports 8 types:
1. **E-commerce** - Online stores, product catalogs
2. **Blog** - Content sites, personal blogs
3. **Portfolio** - Personal/professional portfolios
4. **SaaS** - Software-as-a-Service platforms
5. **Restaurant** - Menus, reservations, food sites
6. **Corporate** - Business websites
7. **Agency** - Creative agency sites
8. **Landing Page** - Single-page marketing sites

### How long does generation take?

Depends on the model:
- **Llama 3.2 3B**: 30-90 seconds
- **Llama 3.1 8B**: 1-3 minutes
- **Qwen 2.5 Coder 14B**: 2-5 minutes
- **API models**: 30-120 seconds

First generation with a model takes longer (loading time).

### What's included in the generated website?

A complete, production-ready package:
- ✅ React frontend with TypeScript
- ✅ Multiple pages and components
- ✅ Responsive design (mobile-friendly)
- ✅ FastAPI backend with Python
- ✅ API endpoints and data models
- ✅ Tailwind CSS styling
- ✅ Modern animations and effects
- ✅ README and deployment instructions

### Can I customize the generated code?

**Absolutely!** The generated code is:
- Clean and readable
- Well-commented
- Standard React/FastAPI patterns
- Easy to modify and extend
- Yours to use however you want (MIT License)

### Can I generate multiple websites?

Yes! Generate as many as you want:
- Each gets a unique download
- No limits on generations
- All stored separately
- Works with any model

---

## Technical Questions

### Which programming languages are used?

**Generated Code:**
- Frontend: TypeScript + React
- Backend: Python + FastAPI
- Styling: Tailwind CSS

**The Tool Itself:**
- Backend: Python + FastAPI
- Frontend: TypeScript + React + Vite

### Does this work offline?

**Yes!** Once set up:
- Download models once
- Generate websites offline
- No internet needed (except for API models)
- Complete privacy

### How much disk space do I need?

**Application:** ~500MB

**Models:**
- Llama 3.2 3B: 2GB
- Llama 3.1 8B: 5GB
- Gemma 2 9B: 5GB
- Qwen 2.5 Coder 14B: 8GB
- Code Llama 13B: 7GB

**Generated sites:** ~50-100MB each

**Total recommended:** 20GB free space

### Can I use my GPU?

**Yes!** Ollama automatically detects and uses:
- NVIDIA GPUs (CUDA)
- AMD GPUs (ROCm)
- Apple Silicon (Metal)

This significantly speeds up generation.

### What ports does it use?

- **Ollama:** 11434
- **Backend:** 8000
- **Frontend:** 5173

All can be changed in configuration if needed.

---

## Model Questions

### Can I use multiple models?

**Yes!** Download multiple models:
```bash
ollama pull llama3.2:3b
ollama pull qwen2.5-coder:14b
```

Then switch between them in the UI dropdown.

### Do models stay loaded in memory?

**Yes**, after first use:
- Model stays in RAM
- Subsequent generations are faster
- Restart Ollama to free memory

### How do I remove a model?

```bash
# List models
ollama list

# Remove a model
ollama rm llama3.2:3b
```

### Can I use API and local models together?

**Yes!** Configure both:
- Set up .env with API keys
- Keep Ollama running
- Choose any model in the UI

Best of both worlds!

---

## Troubleshooting

### "Ollama not running" error

**Solution:**
```bash
# Start Ollama in a terminal
ollama serve
```

Keep this terminal open while using the tool.

### "Model not found" error

**Solution:**
```bash
# Pull the model first
ollama pull qwen2.5-coder:14b

# Verify it's installed
ollama list
```

### Generation is very slow

**Solutions:**
1. Use a smaller/faster model
2. Close other applications
3. Use a GPU if available
4. First generation is always slower (loading)

### Out of memory

**Solutions:**
1. Switch to smaller model (Llama 3.2 3B)
2. Close other applications
3. Restart Ollama
4. Check RAM usage with task manager

### "WindowsPath object has no attribute walk" error

**This error has been FIXED in v2.1.0+**

If you see this error, you're using an older version. Update to v2.1.0 or later.

**Technical details:** 
- Error was caused by using `Path.walk()` which only exists in Python 3.12+
- Fixed by using `os.walk()` which works in Python 3.9+
- If you must use the old version, upgrade to Python 3.12+

### Backend won't start

**Check:**
1. Python version: `python --version` (need 3.9+)
2. Virtual environment activated
3. Dependencies installed: `pip install -r requirements.txt`
4. Port 8000 not in use

### Frontend won't start

**Check:**
1. Node.js version: `node --version` (need 18+)
2. Dependencies installed: `npm install`
3. Backend is running
4. Port 5173 not in use

---

## Performance Questions

### Why is the first generation slow?

Models need to be loaded into memory the first time. Subsequent generations are much faster because the model stays loaded.

### How can I make it faster?

1. **Use a faster model** (Llama 3.2 3B)
2. **Use a GPU** (automatically detected)
3. **Add more RAM** (16GB+ recommended)
4. **Keep Ollama running** between generations
5. **Close other apps** to free resources

### Does it use my GPU?

**Yes**, if you have:
- NVIDIA GPU with CUDA
- AMD GPU with ROCm
- Apple Silicon Mac

Ollama automatically detects and uses it.

---

## Privacy & Security

### Where is my data stored?

**Everything is local:**
- Models: `~/.ollama/models`
- Generated sites: `./generated_sites`
- No cloud storage
- No external logging

### Is my data sent anywhere?

**Only if you use API models:**
- Local models: 100% offline
- Claude/GPT-4: Sent to respective APIs

With local models, **nothing leaves your machine.**

### Can I use this for commercial projects?

**Yes!** MIT License means:
- Free for commercial use
- No attribution required
- Modify as you want
- Sell generated websites

---

## Advanced Questions

### Can I add custom models?

Currently supports Ollama-compatible models. Any model available in Ollama library can be used.

### Can I customize the generation prompts?

Currently, prompts are built-in. Custom prompt support is planned for a future release.

### Can I integrate this into my workflow?

**Yes!** Use the API:
- POST to `/api/v1/generate/start`
- Poll `/api/v1/generate/{id}/status`
- Download from `/api/v1/generate/{id}/download`

See backend docs at `http://localhost:8000/docs`

### Can I deploy generated websites?

**Absolutely!** Generated sites can be deployed to:
- Vercel
- Netlify
- AWS
- Google Cloud
- Your own server
- Anywhere that supports React + FastAPI

---

## Comparison Questions

### vs ChatGPT / Claude?

**Promptless:**
- ✅ No prompts needed
- ✅ Works offline
- ✅ Complete websites (not just code snippets)
- ✅ Specialized for web development

**ChatGPT/Claude:**
- Need detailed prompts
- Requires internet
- Gives code snippets
- More general purpose

### vs GitHub Copilot?

**Promptless:**
- Generates entire projects
- No code editor needed
- Visual feature selection

**Copilot:**
- Line-by-line assistance
- Works in your editor
- Requires coding knowledge

### vs v0.dev / Vercel?

**Promptless:**
- ✅ Runs locally
- ✅ Free (with local models)
- ✅ Complete privacy
- ✅ Full backend included

**v0.dev:**
- Cloud-based
- Some features paid
- Frontend only
- Requires internet

---

## Future Features

### What's coming next?

Planned features:
- Model fine-tuning
- Custom generation templates
- Batch generation
- More website types
- UI-based model management
- Custom styling presets

### Can I contribute?

**Yes!** Contributions welcome:
- Report bugs
- Suggest features
- Submit pull requests
- Improve documentation

---

## Getting Help

### Where can I get support?

1. Check this FAQ
2. Read [INSTALLATION_GUIDE.md](INSTALLATION_GUIDE.md)
3. See [MODELS.md](MODELS.md) for model issues
4. Review [CHANGELOG.md](CHANGELOG.md) for known issues
5. Check Ollama docs: https://ollama.ai/docs

### How do I report a bug?

Please include:
1. Operating system and version
2. Python and Node.js versions
3. Model being used
4. Steps to reproduce
5. Error messages (if any)

---

## Quick Tips

### Top 5 Tips for Best Results

1. **Start small** - Use Llama 3.2 3B for first test
2. **Be specific** - Select relevant features from word pile
3. **Close apps** - Free up RAM before generation
4. **Keep running** - Don't restart Ollama between generations
5. **Upgrade model** - Move to Qwen 2.5 Coder for production

### Common Mistakes

❌ Not running Ollama first
✅ Always start `ollama serve` before backend

❌ Using wrong model name
✅ Include version tag: `qwen2.5-coder:14b`

❌ Expecting instant results
✅ Be patient - first generation takes longer

❌ Closing Ollama between uses
✅ Keep it running for faster subsequent generations

---

**Still have questions?** Open an issue or check the documentation!
