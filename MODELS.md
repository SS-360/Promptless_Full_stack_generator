# 🤖 Model Selection Guide

## Overview

This guide helps you choose the best local LLM model for your needs. All models run locally via Ollama, ensuring complete privacy and no API costs.

## Quick Recommendation

**Just getting started?** Use **Llama 3.2 3B**
- Fastest download (2GB)
- Lowest memory usage
- Good enough for most projects
- Command: `ollama pull llama3.2:3b`

**Want best quality?** Use **Qwen 2.5 Coder 14B**
- Best code generation quality
- Specialized for web development
- Worth the wait if you have the resources
- Command: `ollama pull qwen2.5-coder:14b`

---

## Detailed Comparison

### 1. Qwen 2.5 Coder 14B ⭐ RECOMMENDED

**Best for**: Professional projects, complex websites, production code

```bash
ollama pull qwen2.5-coder:14b
```

**Specs:**
- Size: ~8GB
- RAM Required: 10-12GB
- Speed: Moderate (2-5 min per website)
- Quality: ⭐⭐⭐⭐⭐

**Pros:**
- Specifically trained for code generation
- Best understanding of web development patterns
- Produces cleanest, most maintainable code
- Excellent at following React/TypeScript best practices
- Great at creating FastAPI backends

**Cons:**
- Largest download
- Highest memory usage
- Slower generation times

**When to use:**
- Client projects or portfolio pieces
- When code quality matters most
- When you have 12GB+ RAM
- When you can wait 2-5 minutes for results

---

### 2. Llama 3.1 8B

**Best for**: General purpose, balanced performance

```bash
ollama pull llama3.1:8b
```

**Specs:**
- Size: ~5GB
- RAM Required: 8-10GB
- Speed: Fast (1-3 min per website)
- Quality: ⭐⭐⭐⭐

**Pros:**
- Strong general purpose capabilities
- Good at both frontend and backend code
- Balanced speed vs. quality
- Handles complex requirements well
- Meta's latest and most capable Llama model

**Cons:**
- Not specialized for coding
- Slightly larger than Llama 3.2

**When to use:**
- General web development
- When you need good quality without waiting
- When you have 8-10GB RAM available
- For most typical websites

---

### 3. Llama 3.2 3B ⚡ FASTEST

**Best for**: Quick iterations, learning, prototyping

```bash
ollama pull llama3.2:3b
```

**Specs:**
- Size: ~2GB
- RAM Required: 4-6GB
- Speed: Very Fast (<1 min per website)
- Quality: ⭐⭐⭐

**Pros:**
- Fastest download
- Lowest memory requirements
- Near-instant generation
- Great for rapid prototyping
- Perfect for learning

**Cons:**
- May produce simpler code
- Less sophisticated architectures
- Might need more manual refinement

**When to use:**
- Quick experiments
- Learning the tool
- Limited RAM (<8GB)
- Need results immediately
- Iterating on designs

---

### 4. Gemma 2 9B

**Best for**: Google ecosystem, balanced approach

```bash
ollama pull gemma2:9b
```

**Specs:**
- Size: ~5GB
- RAM Required: 8-10GB
- Speed: Moderate (1-3 min per website)
- Quality: ⭐⭐⭐⭐

**Pros:**
- Google's competitive offering
- Good balance of speed and quality
- Strong at structured tasks
- Efficient architecture

**Cons:**
- Not specialized for coding
- Slightly slower than Llama 3.1

**When to use:**
- Alternative to Llama 3.1
- When you want to try different models
- If other models aren't working well

---

### 5. Code Llama 13B

**Best for**: Backend-heavy projects

```bash
ollama pull codellama:13b
```

**Specs:**
- Size: ~7GB
- RAM Required: 10-12GB
- Speed: Moderate (2-4 min per website)
- Quality: ⭐⭐⭐⭐

**Pros:**
- Specialized for coding tasks
- Excellent at API design
- Strong Python/FastAPI skills
- Good code documentation

**Cons:**
- Large download
- Less specialized for frontend
- Slower than smaller models

**When to use:**
- API-heavy projects
- When backend quality is priority
- Complex data models
- When you need good documentation

---

## Performance Comparison Table

| Model | Download | RAM | Speed | Quality | Code | Frontend | Backend |
|-------|----------|-----|-------|---------|------|----------|---------|
| Qwen 2.5 Coder | 8GB | 10-12GB | ⚡ | ⭐⭐⭐⭐⭐ | ⭐⭐⭐⭐⭐ | ⭐⭐⭐⭐⭐ | ⭐⭐⭐⭐⭐ |
| Llama 3.1 8B | 5GB | 8-10GB | ⚡⚡ | ⭐⭐⭐⭐ | ⭐⭐⭐⭐ | ⭐⭐⭐⭐ | ⭐⭐⭐⭐ |
| Llama 3.2 3B | 2GB | 4-6GB | ⚡⚡⚡ | ⭐⭐⭐ | ⭐⭐⭐ | ⭐⭐⭐ | ⭐⭐⭐ |
| Gemma 2 9B | 5GB | 8-10GB | ⚡⚡ | ⭐⭐⭐⭐ | ⭐⭐⭐⭐ | ⭐⭐⭐ | ⭐⭐⭐⭐ |
| Code Llama 13B | 7GB | 10-12GB | ⚡ | ⭐⭐⭐⭐ | ⭐⭐⭐⭐⭐ | ⭐⭐⭐ | ⭐⭐⭐⭐⭐ |

---

## Decision Tree

```
Do you have 12GB+ RAM?
├─ YES → Want best quality?
│  ├─ YES → Use Qwen 2.5 Coder 14B
│  └─ NO → Use Llama 3.1 8B
│
└─ NO → Have less than 8GB RAM?
   ├─ YES → Use Llama 3.2 3B
   └─ NO → Use Llama 3.1 8B or Gemma 2 9B
```

---

## Hardware Recommendations

### Entry Level (4-8GB RAM)
**Recommended Model**: Llama 3.2 3B
- Perfect for learning
- Usable on most laptops
- Fast enough for experimentation

### Mid Range (8-16GB RAM)
**Recommended Model**: Llama 3.1 8B or Gemma 2 9B
- Best balance for most users
- Good quality output
- Reasonable speed

### High End (16GB+ RAM)
**Recommended Model**: Qwen 2.5 Coder 14B
- Professional quality
- Worth the resources
- Best results

### With GPU
**All models run faster with:**
- NVIDIA GPU (8GB+ VRAM)
- AMD GPU (8GB+ VRAM)
- Apple Silicon (M1/M2/M3)

---

## Switching Models

You can download multiple models and switch between them in the UI:

```bash
# Download all models you might use
ollama pull llama3.2:3b
ollama pull llama3.1:8b
ollama pull qwen2.5-coder:14b

# List downloaded models
ollama list

# Remove a model if needed
ollama rm <model-name>
```

In the web UI, just select a different model from the dropdown before generating.

---

## Tips for Best Results

1. **Start small**: Begin with Llama 3.2 3B to test
2. **Upgrade if needed**: Move to larger models if quality isn't enough
3. **Close other apps**: Free up RAM before generation
4. **Use GPU**: Significantly faster if available
5. **Be patient**: First generation always takes longer (model loading)
6. **Keep Ollama running**: Don't restart between generations
7. **Try multiple models**: See what works best for your projects

---

## API Models (Optional)

If you have API keys, these models offer the highest quality:

### Claude Sonnet 4 (Anthropic)
- Highest quality code generation
- Best understanding of requirements
- Fastest generation (cloud-based)
- Cost: ~$3 per million tokens
- Requires ANTHROPIC_API_KEY in .env

### GPT-4 (OpenAI)
- Most creative
- Great at unique designs
- Excellent documentation
- Cost: ~$30 per million tokens
- Requires OPENAI_API_KEY in .env

---

## Troubleshooting Models

### Model won't download
- Check internet connection
- Verify Ollama is running: `ollama serve`
- Try again: `ollama pull <model-name>`

### Out of memory during generation
- Switch to smaller model
- Close other applications
- Restart Ollama: Close terminal, run `ollama serve` again

### Model loads slowly
- First load is always slower
- Subsequent generations are faster
- Consider faster model if speed is critical

### Poor quality output
- Try larger model (e.g., upgrade from 3B to 8B)
- Provide more specific feature selections
- Use Qwen 2.5 Coder for best quality

---

**Need more help?** Check the main README.md or INSTALLATION_GUIDE.md
