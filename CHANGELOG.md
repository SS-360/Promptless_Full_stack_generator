# Changelog - Promptless Website Generator

## Version 2.1.0 - Local LLM Edition (2025-02-16)

### 🎉 Major Features

#### Local LLM Support
- ✅ Full integration with Ollama for local model inference
- ✅ Complete privacy - all processing can be done offline
- ✅ No API keys required for local models
- ✅ Real-time model availability checking

#### Supported Models
- ✅ **Qwen 2.5 Coder 14B** - Best for code generation
- ✅ **Llama 3.1 8B** - Strong general purpose (NEW)
- ✅ **Llama 3.2 3B** - Fast & efficient (NEW)
- ✅ **Gemma 2 9B** - Balanced performance
- ✅ **Code Llama 13B** - Specialized for coding
- ✅ **Claude Sonnet 4** - API model (optional)
- ✅ **GPT-4** - API model (optional)

### 🐛 Bug Fixes

#### Backend Fixes
1. **Fixed LLMService Import Error**
   - Changed incorrect import from `LLMService` to `LocalLLMService`
   - Updated all references throughout the codebase
   - Files affected: `website_generator.py`, `ollama.py`

2. **Fixed Missing Ollama Router**
   - Added ollama router to main.py
   - Now properly exposes Ollama management endpoints
   - Fixes 404 errors when checking Ollama status

3. **Fixed Model Name Mappings**
   - Added explicit mappings for all model variations
   - Supports both short names (e.g., "qwen") and full names (e.g., "qwen2.5-coder:14b")
   - Prevents model not found errors

4. **Fixed Default Model Configuration**
   - Changed default from "claude" to "qwen2.5-coder:14b"
   - Ensures local-first operation
   - No API keys required for basic usage

5. **Fixed Path.walk() Compatibility Issue** ⭐ CRITICAL
   - Replaced `Path.walk()` with `os.walk()` for Python 3.9+ compatibility
   - Path.walk() only exists in Python 3.12+
   - Fixes "WindowsPath object has no attribute walk" error
   - Ensures ZIP file creation works on all supported Python versions

#### Frontend Fixes
1. **Updated Model Options**
   - Added Llama 3.1 8B to model selector
   - Clarified model versions (3.1 vs 3.2)
   - Added proper model tags with sizes

2. **Fixed Model Value Mismatch**
   - Model values now match backend expectations
   - Includes proper version tags (e.g., ":14b", ":8b", ":3b")
   - Prevents model selection errors

3. **Fixed API Model Names**
   - Claude: Now uses "claude-sonnet-4-20250514"
   - GPT-4: Now uses "gpt-4"
   - Proper name resolution in backend

### ✨ Improvements

#### Documentation
- ✅ Comprehensive README with local LLM focus
- ✅ Detailed INSTALLATION_GUIDE with step-by-step setup
- ✅ Quick Start guide for 5-minute setup
- ✅ MODELS.md with detailed model comparisons
- ✅ Enhanced troubleshooting sections

#### Configuration
- ✅ Created .env.example with all options documented
- ✅ Clear comments for each setting
- ✅ Separate sections for local vs API models
- ✅ Default values favor local operation

#### User Experience
- ✅ Model selection shows type (Local vs API)
- ✅ Size information for each model
- ✅ Performance indicators
- ✅ Ollama status checking in UI
- ✅ Better error messages

#### Windows Support
- ✅ Improved SETUP_WINDOWS.bat with Ollama checks
- ✅ Enhanced START_BACKEND.bat with status verification
- ✅ Clear instructions in batch files
- ✅ Better error handling

### 🔧 Technical Changes

#### Backend Architecture
```
- Fixed service imports across all modules
- Added Ollama health checking
- Implemented model pulling via API
- Enhanced error handling for offline operation
- Better fallback mechanisms
```

#### API Endpoints (New)
```
GET  /api/v1/ollama/status        - Check Ollama status
GET  /api/v1/ollama/models        - List available models
POST /api/v1/ollama/pull/{model}  - Download a model
GET  /api/v1/models/info          - Get all model info
```

#### Configuration Updates
```python
# Old default
DEFAULT_MODEL = "claude"  # Required API key

# New default
DEFAULT_MODEL = "qwen2.5-coder:14b"  # Local, no API key
```

### 📊 Performance

- Local models run at native speed (no network latency)
- GPU acceleration automatically used when available
- Model caching reduces subsequent load times
- Efficient memory management for multiple models

### 🔒 Privacy & Security

- All data stays on your machine
- No external API calls required (unless using API models)
- Complete control over model selection
- No data logging or tracking

### 📦 Dependencies

No new dependencies added - uses existing Ollama installation.

Required:
- Python 3.9+
- Node.js 18+
- Ollama (new requirement)

Optional:
- Anthropic API key (for Claude)
- OpenAI API key (for GPT-4)

### ⚠️ Breaking Changes

**Model Selection:**
- Model names now require version tags (e.g., "qwen2.5-coder:14b" instead of "qwen2.5-coder")
- Frontend must specify full model name or use mapping

**Configuration:**
- Default model changed from "claude" to "qwen2.5-coder:14b"
- Requires Ollama to be running for local models

**Migration Path:**
1. Install Ollama
2. Pull at least one model
3. Start Ollama server
4. Update any custom configurations

### 🎯 What's Next

Planned for future releases:
- Model fine-tuning support
- Custom model integration
- Batch generation
- Model performance analytics
- UI for model management

### 📝 Notes

- First generation with a model takes longer (loading time)
- Subsequent generations are faster (model stays in memory)
- Recommended: Start with Llama 3.2 3B for testing
- Upgrade to larger models as needed

### 🙏 Credits

- Ollama team for local LLM infrastructure
- Meta for Llama models
- Alibaba Cloud for Qwen models
- Google for Gemma models
- Meta for Code Llama

---

## Version 2.0.0 - Original Release

### Features
- React + TypeScript frontend
- FastAPI backend
- Claude API integration
- Word pile feature selection
- Multiple website types
- Dark theme UI

### Known Issues (Fixed in 2.1.0)
- Required API keys for operation
- No local model support
- Import errors in services
- Missing Ollama endpoints
- Model name mismatches

---

For full documentation, see:
- README.md - Overview and quick start
- INSTALLATION_GUIDE.md - Detailed setup
- MODELS.md - Model selection guide
- QUICKSTART.md - 5-minute setup
