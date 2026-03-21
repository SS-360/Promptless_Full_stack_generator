# Promptless Full Stack Creator - ENHANCED EDITION 🚀

> AI-Powered Website Generator with 3x More Files and Professional Features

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

## What's New in Enhanced Edition? ✨

### Massive File Generation Upgrade
- **Before:** 29 files per generation
- **After:** 65-80+ files per generation
- **Improvement:** 3x more comprehensive output

### New Features Added

#### 🎨 Frontend Enhancements
- **20-25 React Components** (up from 8)
  - Navigation: Header, Footer, Sidebar, Breadcrumb, MobileMenu
  - Layout: Container, Grid, Section, ContentSection
  - Interactive: Modal, Dialog, Carousel, Tabs, Accordion, Dropdown, Tooltip
  - Forms: Input, Button, Select, Checkbox, ContactForm, FormInput
  - Content: Card, Hero, FeatureGrid, PricingCard, ProductCard
  - Media: ImageGallery, Lightbox
  - E-commerce: ShoppingCart, CheckoutForm
  - Reviews: TestimonialCard, ReviewsList
  - Search: SearchBar, SearchResults
  - UI Elements: Badge

- **12-15 Pages** (up from 8)
  - Core: Home, About, Services, Contact
  - Type-Specific: Products, Cart, Checkout, Blog, Portfolio, etc.
  - Utility: Privacy, Terms, FAQ, 404 NotFound
  - Dynamic: Based on website type and features

- **Utility Files** (NEW!)
  - `hooks/useApi.ts` - API calling hook
  - `hooks/useForm.ts` - Form handling
  - `hooks/useLocalStorage.ts` - Local storage management
  - `utils/api.ts` - API configuration
  - `utils/validation.ts` - Form validation utilities
  - `utils/format.ts` - Formatting helpers (currency, dates, text)
  - `utils/constants.ts` - App constants and config
  - `types/index.ts` - TypeScript interfaces and types

#### ⚙️ Backend Enhancements
- **8-12 Backend Files** (up from 2-3)
  - `api/routes.py` - Organized API routes
  - `schemas/models.py` - Enhanced Pydantic models
  - `core/config.py` - Configuration management
  - `core/middleware.py` - Request/response middleware
  - `core/database.py` - Database connection (optional)
  - `models/models.py` - SQLAlchemy models (optional)

#### 🐳 Deployment & DevOps (NEW!)
- **Docker Support**
  - `docker-compose.yml` - Multi-service orchestration
  - `frontend/Dockerfile` - Frontend containerization
  - `backend/Dockerfile` - Backend containerization
  - `.dockerignore` files for both services

- **Environment Configuration**
  - `.env.example` - Environment variables template
  - Proper separation of dev/prod configs

- **Development Tools**
  - `Makefile` - Convenient commands for common tasks
  - `vercel.json` - Deployment configuration for Vercel

---

## Quick Start 🏃‍♂️

### Prerequisites
- Python 3.9+
- Node.js 18+
- npm or yarn
- Local LLM (Ollama or LM Studio) OR OpenAI API key

### Installation

1. **Clone or Extract the Project**
```bash
cd promptless-enhanced-complete
```

2. **Backend Setup**
```bash
cd backend
pip install -r requirements.txt
```

3. **Frontend Setup**
```bash
cd frontend
npm install
```

4. **Environment Configuration**
```bash
# Copy the example env file
cp .env.example .env

# Edit .env and configure:
# - LLM_SERVICE (ollama/lmstudio/openai)
# - API keys if using OpenAI
# - Model names
```

### Running the Application

#### Option 1: Traditional Method
```bash
# Terminal 1 - Backend
cd backend
uvicorn app.main:app --reload --port 8000

# Terminal 2 - Frontend
cd frontend
npm run dev
```

#### Option 2: Using Docker
```bash
# From project root
docker-compose up
```

#### Option 3: Using Makefile
```bash
make install  # Install dependencies
make dev      # Start development servers
make docker-up # Start with Docker
```

### Access the Application
- **Frontend:** http://localhost:5173
- **Backend API:** http://localhost:8000
- **API Docs:** http://localhost:8000/docs

---

## How to Use 🎯

1. **Open the Frontend** (http://localhost:5173)

2. **Choose Website Type**
   - Portfolio
   - E-commerce
   - Blog
   - Corporate
   - Landing Page
   - Custom

3. **Select Features**
   - Responsive Design
   - Contact Form
   - Image Gallery
   - Shopping Cart
   - Search Functionality
   - Testimonials
   - Blog
   - And many more...

4. **Describe Your Vision**
   - Add custom requirements
   - Specify design preferences
   - Include branding details

5. **Upload Assets** (Optional)
   - Logo images
   - Brand colors
   - Reference files

6. **Generate!**
   - Wait 2-5 minutes for AI generation
   - Download your complete website package
   - Extract and run locally

---

## Generated Project Structure 📁

```
generated-website/
├── frontend/
│   ├── src/
│   │   ├── components/      # 20-25 React components
│   │   │   ├── Header.tsx
│   │   │   ├── Footer.tsx
│   │   │   ├── Modal.tsx
│   │   │   ├── Carousel.tsx
│   │   │   └── ... (20+ more)
│   │   ├── pages/           # 12-15 pages
│   │   │   ├── Home.tsx
│   │   │   ├── About.tsx
│   │   │   ├── Products.tsx
│   │   │   ├── Privacy.tsx
│   │   │   └── ... (10+ more)
│   │   ├── hooks/           # Custom React hooks
│   │   │   ├── useApi.ts
│   │   │   ├── useForm.ts
│   │   │   └── useLocalStorage.ts
│   │   ├── utils/           # Utility functions
│   │   │   ├── api.ts
│   │   │   ├── validation.ts
│   │   │   ├── format.ts
│   │   │   └── constants.ts
│   │   ├── types/           # TypeScript types
│   │   │   └── index.ts
│   │   ├── App.tsx
│   │   ├── main.tsx
│   │   └── index.css
│   ├── public/
│   ├── index.html
│   ├── package.json
│   ├── vite.config.ts
│   ├── tailwind.config.js
│   ├── tsconfig.json
│   ├── Dockerfile
│   └── .dockerignore
│
├── backend/
│   ├── app/
│   │   ├── api/
│   │   │   └── routes.py
│   │   ├── core/
│   │   │   ├── config.py
│   │   │   ├── middleware.py
│   │   │   └── database.py
│   │   ├── models/
│   │   │   └── models.py
│   │   ├── schemas/
│   │   │   └── models.py
│   │   └── main.py
│   ├── requirements.txt
│   ├── Dockerfile
│   └── .dockerignore
│
├── docker-compose.yml
├── .env.example
├── .gitignore
├── Makefile
├── vercel.json
└── README.md
```

---

## Features Comparison 📊

| Feature | Original | Enhanced |
|---------|----------|----------|
| Components Generated | 8 | 20-25 |
| Pages Generated | 8 | 12-15 |
| Utility Files | 0 | 8 |
| Backend Files | 2-3 | 8-12 |
| Deployment Files | 0 | 8 |
| **Total Files** | **~29** | **65-80+** |
| Docker Support | ❌ | ✅ |
| Custom Hooks | ❌ | ✅ |
| TypeScript Types | ❌ | ✅ |
| Form Validation | ❌ | ✅ |
| API Utilities | ❌ | ✅ |
| Database Models | ❌ | ✅ |
| Middleware | ❌ | ✅ |
| Production Ready | Partial | ✅ |

---

## Technical Stack 🛠️

### Frontend
- **Framework:** React 18 + TypeScript
- **Build Tool:** Vite 5
- **Styling:** Tailwind CSS 3
- **Routing:** React Router v6
- **HTTP Client:** Axios
- **Icons:** Lucide React

### Backend
- **Framework:** FastAPI
- **Language:** Python 3.11+
- **Validation:** Pydantic v2
- **Server:** Uvicorn
- **Database:** SQLAlchemy (optional)

### AI/LLM
- **Supported Models:**
  - Ollama (Local)
  - LM Studio (Local)
  - OpenAI GPT-4/GPT-3.5 (API)
  - Anthropic Claude (API)
- **Default:** Ollama with Llama 3

### DevOps
- **Containerization:** Docker + Docker Compose
- **Deployment:** Vercel, Netlify, or custom VPS
- **CI/CD:** GitHub Actions ready

---

## Enhanced Components List 🎨

### Navigation & Layout
- Header, Footer, Sidebar, MobileMenu, Breadcrumb
- Container, Grid, Section, ContentSection

### Interactive Elements
- Modal, Dialog, Dropdown, Tooltip, Badge
- Carousel, Tabs, Accordion

### Forms & Inputs
- Button, Input, Select, Checkbox
- ContactForm, FormInput, FormTextarea

### Content Display
- Card, Hero, FeatureGrid, PricingCard
- TestimonialCard, ReviewsList
- ImageGallery, Lightbox

### E-commerce
- ProductCard, ShoppingCart, CheckoutForm

### Search & Discovery
- SearchBar, SearchResults

---

## Generated Pages Types 📄

### Core Pages (Always Generated)
- Home, About, Services/Products, Contact

### E-commerce Specific
- Products, ProductDetail, Cart, Checkout

### Blog Specific
- Blog, BlogPost, Author, Categories

### Portfolio Specific
- Portfolio, Project, Resume

### Utility Pages (Always Included)
- Privacy Policy, Terms of Service, FAQ, 404 Not Found

### Optional (Feature-Based)
- Pricing, Testimonials, Gallery, Team, Careers

---

## API Endpoints 🔌

### Health Check
```
GET /health
```

### Website Generation
```
POST /api/generate
Body: {
  "website_type": "portfolio",
  "selected_words": ["responsive", "gallery", "contact"],
  "expectations": "Modern and minimalist design",
  "model": "llama3"
}
```

### Download Generated Site
```
GET /api/download/{generation_id}
```

---

## Environment Variables ⚙️

```bash
# Backend Configuration
PORT=8000
DEBUG=True
DATABASE_URL=sqlite:///./app.db
SECRET_KEY=your-secret-key

# Frontend Configuration
VITE_API_URL=http://localhost:8000
VITE_APP_NAME=My Generated Website

# LLM Configuration
LLM_SERVICE=ollama  # ollama, lmstudio, or openai
OLLAMA_BASE_URL=http://localhost:11434
OPENAI_API_KEY=sk-...

# Optional Services
SMTP_HOST=smtp.gmail.com
SMTP_PORT=587
EMAIL_FROM=noreply@yoursite.com
```

---

## Development Commands 💻

### Using Make
```bash
make help          # Show all commands
make install       # Install all dependencies
make dev           # Start development servers
make build         # Build for production
make docker-up     # Start with Docker
make docker-down   # Stop Docker containers
make clean         # Clean build artifacts
```

### Manual Commands

**Backend:**
```bash
cd backend
uvicorn app.main:app --reload --port 8000
python -m pytest  # Run tests
```

**Frontend:**
```bash
cd frontend
npm run dev       # Development server
npm run build     # Production build
npm run preview   # Preview production build
npm run lint      # Lint code
```

---

## Deployment Options 🚀

### Option 1: Docker (Recommended)
```bash
docker-compose up -d
```

### Option 2: Vercel (Frontend) + Railway (Backend)
```bash
# Frontend to Vercel
cd frontend
vercel

# Backend to Railway
cd backend
# Connect via Railway dashboard
```

### Option 3: Traditional VPS
```bash
# Install dependencies
make install

# Build frontend
cd frontend && npm run build

# Set up systemd services for backend
# Configure Nginx reverse proxy
```

---

## Configuration Files 📋

### docker-compose.yml
Multi-service orchestration with:
- Frontend service (port 5173)
- Backend service (port 8000)
- Shared network
- Volume mounting for development

### Dockerfile (Frontend)
- Node 18 Alpine base
- Optimized layer caching
- Development mode by default
- Production build option

### Dockerfile (Backend)
- Python 3.11 slim base
- Minimal system dependencies
- Hot reload for development
- Production-ready uvicorn

### Makefile
Convenient commands for:
- Installation
- Development
- Building
- Docker management
- Cleanup

---

## Troubleshooting 🔧

### Backend won't start
```bash
# Check Python version
python --version  # Should be 3.9+

# Reinstall dependencies
pip install -r backend/requirements.txt --force-reinstall

# Check port availability
lsof -i :8000
```

### Frontend won't start
```bash
# Check Node version
node --version  # Should be 18+

# Clear cache and reinstall
rm -rf node_modules package-lock.json
npm install

# Check port availability
lsof -i :5173
```

### LLM Connection Issues
```bash
# For Ollama
ollama list  # Check if model is pulled
ollama pull llama3  # Pull if needed
curl http://localhost:11434/api/generate  # Test connectivity

# For OpenAI
echo $OPENAI_API_KEY  # Verify key is set
```

### Generation Takes Too Long
- Use a smaller model (e.g., llama3 instead of llama3:70b)
- Reduce max_tokens in prompts
- Check system resources (CPU, RAM)
- Enable GPU acceleration if available

### Docker Issues
```bash
# Rebuild containers
docker-compose down
docker-compose build --no-cache
docker-compose up

# Check logs
docker-compose logs -f backend
docker-compose logs -f frontend
```

---

## Performance Tips ⚡

1. **Use GPU for LLM** - Significant speedup for local models
2. **Concurrent Generation** - Process multiple components in parallel
3. **Caching** - Cache frequently used component templates
4. **Resource Limits** - Set appropriate max_tokens for each generation
5. **Batch Processing** - Generate similar components together

---

## Customization Guide 🎨

### Adding New Components
1. Edit `backend/app/services/generation/ai_website_generator.py`
2. Add component name to `component_types` list
3. Generator will create it automatically

### Adding New Pages
1. Edit the `_generate_pages` method
2. Add page name to `page_names` list
3. Optionally add custom requirements in `_get_page_requirements`

### Modifying Prompts
- Component prompts: Line ~208
- Page prompts: Line ~270
- Backend prompts: Line ~355

### Changing Default Colors
- Edit `_create_specification` method (Line ~91)
- Modify default color palette

---

## Contributing 🤝

We welcome contributions! Areas for improvement:
- Additional component types
- More page templates
- Better prompt engineering
- Performance optimizations
- Additional LLM providers
- Testing suite expansion

---

## License 📄

[Your License Here - e.g., MIT]

---

## Support 💬

- **Issues:** [GitHub Issues]
- **Discussions:** [GitHub Discussions]
- **Email:** support@yourproject.com
- **Discord:** [Your Discord Server]

---

## Changelog 📝

### Enhanced Edition v2.0.0
- ✅ Increased file generation from 29 to 65-80+
- ✅ Added 12+ new component types
- ✅ Added 7+ new page types
- ✅ Created utility files system (hooks, utils, types)
- ✅ Enhanced backend with proper structure
- ✅ Added Docker support
- ✅ Added deployment configurations
- ✅ Improved prompt engineering
- ✅ Better error handling
- ✅ Production-ready outputs

### Original v1.0.0
- Basic website generation
- 8 components, 8 pages
- Simple backend
- Manual deployment

---

## Credits 👏

Enhanced Edition developed with:
- Original Promptless NextGen by [Original Author]
- Enhanced by Claude (Anthropic)
- Powered by open source LLMs

---

## What's Next? 🔮

Planned features:
- [ ] Database integration with migrations
- [ ] Authentication & user management
- [ ] Admin dashboard
- [ ] Real-time preview
- [ ] Template marketplace
- [ ] Multi-language support
- [ ] Mobile app generator
- [ ] API documentation generator

---

**Built by TEAM RED CORE DOMINION**

Start generating professional websites in minutes, not days!
