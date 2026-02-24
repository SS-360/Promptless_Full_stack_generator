from fastapi import APIRouter, HTTPException
from typing import List
import random

from app.schemas.generation import WordPileRequest, WordPileResponse

router = APIRouter()

# Predefined word pools for different website types
WORD_POOLS = {
    "e-commerce": {
        "base": [
            "products", "cart", "checkout", "payment", "shipping",
            "wishlist", "reviews", "categories", "search", "filters",
            "inventory", "orders", "returns", "discounts", "coupons"
        ],
        "products": ["catalog", "grid", "list", "details", "variants", "images", "zoom"],
        "cart": ["add-to-cart", "quantity", "subtotal", "remove", "update"],
        "checkout": ["billing", "shipping-address", "payment-method", "order-summary"],
        "payment": ["credit-card", "paypal", "stripe", "secure", "ssl"],
        "shipping": ["tracking", "carriers", "rates", "delivery", "expedited"],
        "reviews": ["ratings", "comments", "verified", "helpful", "images"],
        "categories": ["navigation", "breadcrumbs", "subcategories", "filters"],
        "search": ["autocomplete", "suggestions", "filters", "sort"],
        "wishlist": ["save-for-later", "share", "move-to-cart"],
        "inventory": ["stock", "availability", "notifications", "low-stock"],
        "orders": ["history", "tracking", "status", "reorder", "cancel"],
        "discounts": ["promo-codes", "sales", "percentage", "bundle-deals"]
    },
    "blog": {
        "base": [
            "articles", "authors", "categories", "tags", "comments",
            "search", "archive", "featured", "newsletter", "social-share",
            "rss", "pagination", "related-posts", "sidebar", "widgets"
        ],
        "articles": ["publish", "drafts", "edit", "preview", "seo"],
        "authors": ["bio", "avatar", "social-links", "posts-count"],
        "categories": ["hierarchy", "navigation", "colors", "icons"],
        "tags": ["cloud", "filter", "autocomplete", "suggestions"],
        "comments": ["replies", "moderation", "likes", "notifications"],
        "search": ["full-text", "filters", "sort", "autocomplete"],
        "featured": ["carousel", "grid", "highlights", "trending"],
        "newsletter": ["subscribe", "email", "popup", "frequency"],
        "social-share": ["facebook", "twitter", "linkedin", "pinterest"]
    },
    "portfolio": {
        "base": [
            "projects", "about", "skills", "experience", "education",
            "contact", "resume", "testimonials", "gallery", "services",
            "achievements", "certifications", "blog", "case-studies"
        ],
        "projects": ["showcase", "filtering", "modal", "details", "github"],
        "skills": ["progress-bars", "icons", "categories", "proficiency"],
        "experience": ["timeline", "companies", "roles", "achievements"],
        "testimonials": ["carousel", "ratings", "photos", "companies"],
        "gallery": ["lightbox", "filtering", "masonry", "categories"],
        "contact": ["form", "email", "social", "location", "availability"]
    },
    "saas": {
        "base": [
            "features", "pricing", "signup", "login", "dashboard",
            "integrations", "api", "documentation", "support", "billing",
            "analytics", "notifications", "settings", "team", "security"
        ],
        "features": ["comparison", "demos", "screenshots", "benefits"],
        "pricing": ["tiers", "toggle", "features-list", "cta", "faq"],
        "dashboard": ["metrics", "charts", "widgets", "real-time"],
        "integrations": ["logos", "categories", "api-docs", "webhooks"],
        "support": ["chat", "tickets", "knowledge-base", "faq"],
        "billing": ["invoices", "payment-methods", "history", "subscriptions"],
        "team": ["members", "roles", "permissions", "invitations"],
        "settings": ["profile", "notifications", "preferences", "security"]
    },
    "restaurant": {
        "base": [
            "menu", "reservations", "gallery", "about", "contact",
            "reviews", "hours", "location", "delivery", "catering",
            "events", "specials", "chef", "ambiance", "cuisines"
        ],
        "menu": ["categories", "items", "prices", "allergens", "images"],
        "reservations": ["booking", "calendar", "party-size", "time-slots"],
        "gallery": ["photos", "lightbox", "categories", "atmosphere"],
        "delivery": ["ordering", "zones", "tracking", "partners"],
        "catering": ["packages", "menu", "quotes", "events"],
        "events": ["calendar", "private-dining", "booking", "packages"]
    },
    "corporate": {
        "base": [
            "about", "services", "team", "careers", "contact",
            "news", "case-studies", "partners", "industries", "solutions",
            "testimonials", "locations", "leadership", "values"
        ],
        "services": ["offerings", "expertise", "process", "benefits"],
        "team": ["profiles", "departments", "expertise", "linkedin"],
        "careers": ["openings", "apply", "culture", "benefits"],
        "case-studies": ["success-stories", "metrics", "industries"],
        "partners": ["logos", "types", "benefits", "testimonials"]
    },
    "agency": {
        "base": [
            "work", "services", "process", "team", "contact",
            "case-studies", "clients", "expertise", "awards", "blog",
            "careers", "culture", "manifesto", "testimonials"
        ],
        "work": ["portfolio", "filtering", "categories", "case-studies"],
        "services": ["offerings", "process", "expertise", "pricing"],
        "process": ["steps", "timeline", "methodology", "tools"],
        "clients": ["logos", "testimonials", "industries", "partnerships"],
        "awards": ["achievements", "recognition", "certifications"]
    },
    "landing": {
        "base": [
            "hero", "features", "benefits", "pricing", "testimonials",
            "cta", "faq", "contact", "demo", "trial",
            "social-proof", "stats", "comparison", "guarantee"
        ],
        "hero": ["headline", "subheadline", "cta", "image", "video"],
        "features": ["icons", "descriptions", "benefits", "screenshots"],
        "benefits": ["before-after", "pain-points", "solutions"],
        "testimonials": ["carousel", "ratings", "photos", "companies"],
        "social-proof": ["logos", "numbers", "badges", "awards"],
        "cta": ["button", "form", "urgency", "guarantee"],
        "faq": ["accordion", "categories", "search", "support"]
    }
}


@router.post("/wordpile/generate", response_model=WordPileResponse)
async def generate_word_pile(request: WordPileRequest):
    """
    Generate initial word pile for a website type
    
    - **website_type**: Type of website
    - **previous_selections**: Previously selected words
    """
    try:
        website_type = request.website_type
        
        # Get base words for this website type
        if website_type not in WORD_POOLS:
            website_type = "landing"  # Default fallback
        
        base_words = WORD_POOLS[website_type]["base"]
        
        # Shuffle and return
        words = base_words.copy()
        random.shuffle(words)
        
        return WordPileResponse(
            words=words[:12],  # Return 12 words
            context=f"Initial suggestions for {website_type} website"
        )
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to generate word pile: {str(e)}")


@router.post("/wordpile/shuffle", response_model=WordPileResponse)
async def shuffle_word_pile(request: WordPileRequest):
    """
    Get related words based on a selection
    
    - **website_type**: Type of website
    - **selected_word**: The word that was just selected
    - **previous_selections**: All previously selected words
    """
    try:
        website_type = request.website_type
        selected_word = request.selected_word
        
        if website_type not in WORD_POOLS:
            website_type = "landing"
        
        word_pool = WORD_POOLS[website_type]
        
        # If there are related words for the selected word, use those
        if selected_word and selected_word in word_pool:
            related_words = word_pool[selected_word]
            words = related_words.copy()
            context = f"Related to '{selected_word}'"
        else:
            # Otherwise, return random words from base
            words = word_pool["base"].copy()
            context = "More suggestions"
        
        # Remove already selected words
        words = [w for w in words if w not in request.previous_selections]
        
        # Shuffle and return
        random.shuffle(words)
        
        return WordPileResponse(
            words=words[:12],
            context=context,
            related_to=selected_word
        )
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to shuffle word pile: {str(e)}")


@router.get("/wordpile/types")
async def get_website_types():
    """Get all available website types"""
    return {
        "types": list(WORD_POOLS.keys()),
        "count": len(WORD_POOLS)
    }


# ── Per-category questions for the QuestionCard ───────────────────────────────

CATEGORY_QUESTIONS = {
    "portfolio": [
        {"id": "name",       "question": "What is your full name?",                          "placeholder": "e.g. Alex Johnson",           "type": "text"},
        {"id": "title",      "question": "What do you do? (your professional title)",        "placeholder": "e.g. Full-Stack Developer",    "type": "text"},
        {"id": "bio",        "question": "Write a short bio about yourself",                 "placeholder": "2-3 sentences about you…",     "type": "textarea"},
        {"id": "skills",     "question": "What are your top skills or technologies?",        "placeholder": "e.g. React, Python, Figma",    "type": "text"},
        {"id": "education",  "question": "What is your educational background?",             "placeholder": "e.g. B.Sc Computer Science…",  "type": "text"},
        {"id": "projects",   "question": "Describe 1-2 projects you want to highlight",     "placeholder": "Project name + brief description", "type": "textarea"},
        {"id": "contact",    "question": "How should people contact you? (email / social)",  "placeholder": "e.g. alex@email.com or @alexdev", "type": "text"},
    ],
    "e-commerce": [
        {"id": "store_name", "question": "What is your store name?",                         "placeholder": "e.g. Urban Threads",           "type": "text"},
        {"id": "product",    "question": "What are you selling?",                            "placeholder": "e.g. handmade jewellery",       "type": "text"},
        {"id": "audience",   "question": "Who is your target customer?",                     "placeholder": "e.g. women aged 20-35",        "type": "text"},
        {"id": "usp",        "question": "What makes your products unique?",                 "placeholder": "e.g. eco-friendly, handmade",  "type": "text"},
        {"id": "price_range","question": "What is your typical price range?",                "placeholder": "e.g. $20 – $200",              "type": "text"},
        {"id": "shipping",   "question": "Do you ship internationally or locally?",          "placeholder": "e.g. US only / worldwide",     "type": "text"},
        {"id": "brand_vibe", "question": "Describe your brand vibe in a few words",          "placeholder": "e.g. minimalist, luxury, fun", "type": "text"},
    ],
    "blog": [
        {"id": "blog_name",  "question": "What is your blog name?",                          "placeholder": "e.g. The Daily Coder",         "type": "text"},
        {"id": "author",     "question": "What is the author's name?",                       "placeholder": "e.g. Jamie Lee",               "type": "text"},
        {"id": "niche",      "question": "What topics does the blog cover?",                 "placeholder": "e.g. web dev, career advice",  "type": "text"},
        {"id": "audience",   "question": "Who is your target reader?",                       "placeholder": "e.g. junior developers",       "type": "text"},
        {"id": "tone",       "question": "What is the tone of your writing?",                "placeholder": "e.g. casual, technical, witty","type": "text"},
        {"id": "frequency",  "question": "How often do you publish?",                        "placeholder": "e.g. weekly, twice a month",   "type": "text"},
        {"id": "cta",        "question": "What should readers do after visiting?",           "placeholder": "e.g. subscribe, share posts",  "type": "text"},
    ],
    "saas": [
        {"id": "product_name","question": "What is your product name?",                      "placeholder": "e.g. TaskFlow",                "type": "text"},
        {"id": "description","question": "Describe what your product does",                  "placeholder": "e.g. project management for remote teams", "type": "textarea"},
        {"id": "audience",   "question": "Who is it for?",                                   "placeholder": "e.g. small businesses, designers", "type": "text"},
        {"id": "main_feature","question": "What is the #1 feature or benefit?",             "placeholder": "e.g. saves 5 hours a week",    "type": "text"},
        {"id": "pricing",    "question": "What are your pricing tiers?",                     "placeholder": "e.g. Free / $9 / $29 per month","type": "text"},
        {"id": "integrations","question": "What tools does it integrate with?",              "placeholder": "e.g. Slack, GitHub, Notion",   "type": "text"},
        {"id": "cta",        "question": "What do you want visitors to do first?",           "placeholder": "e.g. start free trial, book demo", "type": "text"},
    ],
    "restaurant": [
        {"id": "restaurant_name","question": "What is your restaurant name?",                "placeholder": "e.g. Casa Bella",              "type": "text"},
        {"id": "cuisine",    "question": "What cuisine / food type do you serve?",           "placeholder": "e.g. Italian, vegan, BBQ",     "type": "text"},
        {"id": "location",   "question": "Where are you located?",                           "placeholder": "e.g. 42 Oak St, Austin TX",    "type": "text"},
        {"id": "hours",      "question": "What are your opening hours?",                     "placeholder": "e.g. Mon-Fri 11am-10pm",       "type": "text"},
        {"id": "signature",  "question": "What is your signature dish or specialty?",        "placeholder": "e.g. wood-fired Margherita",   "type": "text"},
        {"id": "vibe",       "question": "Describe the ambiance of your restaurant",         "placeholder": "e.g. cozy, romantic, family",  "type": "text"},
        {"id": "reservation","question": "Do you take reservations? How?",                   "placeholder": "e.g. call us / online booking","type": "text"},
    ],
    "corporate": [
        {"id": "company",    "question": "What is your company name?",                       "placeholder": "e.g. Nexus Solutions",         "type": "text"},
        {"id": "industry",   "question": "What industry are you in?",                        "placeholder": "e.g. fintech, consulting",     "type": "text"},
        {"id": "mission",    "question": "What is your company mission or tagline?",         "placeholder": "e.g. Empowering businesses…",  "type": "textarea"},
        {"id": "services",   "question": "What services or products do you offer?",          "placeholder": "e.g. strategy consulting, IT", "type": "textarea"},
        {"id": "team_size",  "question": "How big is your team / company?",                  "placeholder": "e.g. 50 employees, startup",   "type": "text"},
        {"id": "clients",    "question": "Who are your ideal clients?",                      "placeholder": "e.g. Fortune 500 companies",   "type": "text"},
        {"id": "location",   "question": "Where are you based? (or remote?)",                "placeholder": "e.g. New York, global",        "type": "text"},
    ],
    "agency": [
        {"id": "agency_name","question": "What is your agency name?",                        "placeholder": "e.g. Pixel & Co.",             "type": "text"},
        {"id": "specialty",  "question": "What does your agency specialize in?",             "placeholder": "e.g. branding, web design",    "type": "text"},
        {"id": "clients",    "question": "Who are your typical clients?",                    "placeholder": "e.g. startups, local brands",  "type": "text"},
        {"id": "process",    "question": "Describe your agency's work process",              "placeholder": "e.g. discovery → design → build", "type": "textarea"},
        {"id": "team",       "question": "How large is your team?",                          "placeholder": "e.g. 5-person boutique agency","type": "text"},
        {"id": "awards",     "question": "Any notable awards or recognitions?",              "placeholder": "e.g. Awwwards, CSS Design",    "type": "text"},
        {"id": "cta",        "question": "What should potential clients do first?",          "placeholder": "e.g. book a free call",        "type": "text"},
    ],
    "landing": [
        {"id": "product_name","question": "What is the name of your product or offer?",     "placeholder": "e.g. The 30-Day Fitness Plan", "type": "text"},
        {"id": "headline",   "question": "Write your hero headline",                         "placeholder": "e.g. Lose 10 lbs in 30 days", "type": "text"},
        {"id": "audience",   "question": "Who is this landing page for?",                    "placeholder": "e.g. busy professionals",     "type": "text"},
        {"id": "pain_point", "question": "What problem does your offer solve?",              "placeholder": "e.g. no time for the gym",     "type": "textarea"},
        {"id": "benefits",   "question": "List 3 key benefits of your offer",               "placeholder": "e.g. flexible, affordable…",   "type": "textarea"},
        {"id": "price",      "question": "What is the price or offer details?",              "placeholder": "e.g. $49 one-time / free trial","type": "text"},
        {"id": "cta",        "question": "What is your call-to-action text?",               "placeholder": "e.g. Get Instant Access",      "type": "text"},
    ],
}

# Default fallback questions
_DEFAULT_QUESTIONS = [
    {"id": "name",       "question": "What is the name of your website or brand?",   "placeholder": "e.g. My Awesome Brand",        "type": "text"},
    {"id": "description","question": "Describe what your website is about",          "placeholder": "A few sentences…",             "type": "textarea"},
    {"id": "audience",   "question": "Who is your target audience?",                 "placeholder": "e.g. young professionals",     "type": "text"},
    {"id": "style",      "question": "What is your preferred visual style?",         "placeholder": "e.g. minimal, bold, elegant",  "type": "text"},
    {"id": "goal",       "question": "What is the main goal of your website?",       "placeholder": "e.g. generate leads",          "type": "text"},
    {"id": "color",      "question": "Do you have a preferred color palette?",       "placeholder": "e.g. blues and whites",        "type": "text"},
    {"id": "contact",    "question": "What contact info should be shown?",           "placeholder": "e.g. email, phone, address",   "type": "text"},
]


@router.get("/wordpile/questions/{website_type}")
async def get_questions(website_type: str):
    """
    Return 6-7 personalisation questions for a given website category.
    These answers are later injected into AI prompts so content is real,
    not filled with [placeholder] text.
    """
    questions = CATEGORY_QUESTIONS.get(website_type, _DEFAULT_QUESTIONS)
    return {"website_type": website_type, "questions": questions, "count": len(questions)}
