"""
Category-specific question generator.
Returns 6-7 unique, relevant questions based on the chosen website type.
These answers are later injected into the generation prompt so the AI
can create a truly personalised website instead of generic placeholder text.
"""

from fastapi import APIRouter
from pydantic import BaseModel
from typing import List

router = APIRouter()

# ── Question banks — 7 questions per category ─────────────────────────────────

QUESTIONS: dict[str, list[dict]] = {
    "portfolio": [
        {"id": "name",        "label": "What is your full name?",                           "placeholder": "e.g. Alex Johnson",               "type": "text"},
        {"id": "title",       "label": "What is your professional title or role?",          "placeholder": "e.g. Full-Stack Developer",         "type": "text"},
        {"id": "bio",         "label": "Write a short bio about yourself (2-3 sentences).", "placeholder": "e.g. I'm a developer with 5 years…", "type": "textarea"},
        {"id": "skills",      "label": "List your top skills (comma-separated).",           "placeholder": "e.g. React, Python, UI/UX Design",  "type": "text"},
        {"id": "education",   "label": "What is your highest educational qualification?",   "placeholder": "e.g. B.Sc. Computer Science, MIT",  "type": "text"},
        {"id": "projects",    "label": "Name 2-3 key projects you want to highlight.",      "placeholder": "e.g. E-commerce app, AI chatbot",   "type": "text"},
        {"id": "contact",     "label": "What contact details should visitors see?",         "placeholder": "e.g. email, LinkedIn, GitHub URL",  "type": "text"},
    ],
    "e-commerce": [
        {"id": "store_name",  "label": "What is your store name?",                          "placeholder": "e.g. Luxe Threads",                "type": "text"},
        {"id": "tagline",     "label": "Write a catchy tagline for your store.",            "placeholder": "e.g. Fashion that fits your life",  "type": "text"},
        {"id": "products",    "label": "What kind of products do you sell?",                "placeholder": "e.g. handmade jewellery, sneakers", "type": "text"},
        {"id": "audience",    "label": "Who is your target audience?",                      "placeholder": "e.g. women 25-40, sneaker collectors","type": "text"},
        {"id": "usp",         "label": "What makes your store unique?",                     "placeholder": "e.g. eco-friendly, handcrafted",    "type": "text"},
        {"id": "colors",      "label": "Preferred brand colors or style?",                  "placeholder": "e.g. black & gold, minimalist",    "type": "text"},
        {"id": "cta",         "label": "What action should customers take first?",          "placeholder": "e.g. Shop Now, Browse Collections", "type": "text"},
    ],
    "blog": [
        {"id": "blog_name",   "label": "What is your blog name?",                           "placeholder": "e.g. The Daily Coder",             "type": "text"},
        {"id": "niche",       "label": "What topics will you write about?",                 "placeholder": "e.g. tech, travel, personal finance","type": "text"},
        {"id": "author",      "label": "Who is the main author/voice of the blog?",         "placeholder": "e.g. Sarah M., a travel writer",   "type": "text"},
        {"id": "audience",    "label": "Who is your target reader?",                        "placeholder": "e.g. beginner developers, foodies", "type": "text"},
        {"id": "tone",        "label": "What tone does your blog have?",                    "placeholder": "e.g. casual & friendly, professional","type": "text"},
        {"id": "frequency",   "label": "How often will you post?",                          "placeholder": "e.g. weekly, twice a month",        "type": "text"},
        {"id": "cta",         "label": "What do you want readers to do?",                   "placeholder": "e.g. subscribe, share, comment",   "type": "text"},
    ],
    "saas": [
        {"id": "product_name","label": "What is your SaaS product name?",                  "placeholder": "e.g. TaskFlow Pro",                "type": "text"},
        {"id": "problem",     "label": "What problem does it solve?",                       "placeholder": "e.g. teams waste time on status emails","type": "textarea"},
        {"id": "features",    "label": "List 3-4 core features.",                           "placeholder": "e.g. kanban board, time tracking",  "type": "text"},
        {"id": "audience",    "label": "Who is your target customer?",                      "placeholder": "e.g. remote teams, freelancers",   "type": "text"},
        {"id": "pricing",     "label": "Describe your pricing tiers.",                      "placeholder": "e.g. Free / $9 / $29 per month",   "type": "text"},
        {"id": "cta",         "label": "What is the primary call-to-action?",               "placeholder": "e.g. Start Free Trial, Book Demo",  "type": "text"},
        {"id": "testimonial", "label": "Any early user quote or testimonial to show?",      "placeholder": "e.g. Saved us 5 hours a week!",    "type": "text"},
    ],
    "restaurant": [
        {"id": "name",        "label": "What is your restaurant name?",                     "placeholder": "e.g. La Bella Cucina",             "type": "text"},
        {"id": "cuisine",     "label": "What type of cuisine do you serve?",                "placeholder": "e.g. Italian, fusion, vegan",      "type": "text"},
        {"id": "ambiance",    "label": "Describe the ambiance or vibe.",                    "placeholder": "e.g. cozy family, fine dining",    "type": "text"},
        {"id": "signature",   "label": "What are 2-3 signature dishes?",                   "placeholder": "e.g. Truffle Risotto, Tiramisu",   "type": "text"},
        {"id": "location",    "label": "Where are you located?",                            "placeholder": "e.g. 42 Main St, New York",        "type": "text"},
        {"id": "hours",       "label": "What are your opening hours?",                      "placeholder": "e.g. Mon-Sun 11am - 10pm",         "type": "text"},
        {"id": "reservation", "label": "How can guests make a reservation?",                "placeholder": "e.g. call us, online via OpenTable","type": "text"},
    ],
    "corporate": [
        {"id": "company",     "label": "What is your company name?",                        "placeholder": "e.g. Apex Solutions Ltd.",         "type": "text"},
        {"id": "industry",    "label": "What industry are you in?",                         "placeholder": "e.g. fintech, healthcare, logistics","type": "text"},
        {"id": "mission",     "label": "What is your company mission statement?",           "placeholder": "e.g. Empowering businesses with…", "type": "textarea"},
        {"id": "services",    "label": "List your core services or products.",              "placeholder": "e.g. consulting, software, audits", "type": "text"},
        {"id": "clients",     "label": "Who are your typical clients?",                     "placeholder": "e.g. Fortune 500, SMEs, startups",  "type": "text"},
        {"id": "founded",     "label": "When was the company founded?",                     "placeholder": "e.g. 2010",                        "type": "text"},
        {"id": "cta",         "label": "What do you want visitors to do?",                  "placeholder": "e.g. Request a Quote, Contact Us", "type": "text"},
    ],
    "agency": [
        {"id": "agency_name", "label": "What is your agency name?",                         "placeholder": "e.g. Spark Creative Studio",       "type": "text"},
        {"id": "specialty",   "label": "What is your main specialty?",                      "placeholder": "e.g. branding, web design, social", "type": "text"},
        {"id": "tagline",     "label": "Write a tagline for your agency.",                  "placeholder": "e.g. We build brands that stick",  "type": "text"},
        {"id": "clients",     "label": "Name 2-3 notable clients or industries served.",    "placeholder": "e.g. startups, fashion, fintech",   "type": "text"},
        {"id": "services",    "label": "List your key services.",                           "placeholder": "e.g. logo design, SEO, ads",       "type": "text"},
        {"id": "team_size",   "label": "How big is your team?",                             "placeholder": "e.g. 5-person boutique agency",    "type": "text"},
        {"id": "cta",         "label": "What should potential clients do first?",           "placeholder": "e.g. Get a Free Quote, See Our Work","type": "text"},
    ],
    "landing": [
        {"id": "product",     "label": "What product or offer is this page for?",           "placeholder": "e.g. online course, ebook, app",   "type": "text"},
        {"id": "headline",    "label": "Write a compelling headline.",                       "placeholder": "e.g. Learn Python in 30 Days",     "type": "text"},
        {"id": "pain_point",  "label": "What pain point does it solve?",                    "placeholder": "e.g. struggling to get started",   "type": "textarea"},
        {"id": "benefits",    "label": "List 3 key benefits.",                              "placeholder": "e.g. beginner-friendly, lifetime access","type": "text"},
        {"id": "cta",         "label": "What is your primary call-to-action?",              "placeholder": "e.g. Enroll Now, Get Instant Access","type": "text"},
        {"id": "price",       "label": "What is the price or offer?",                       "placeholder": "e.g. $49 one-time, free trial",    "type": "text"},
        {"id": "social_proof","label": "Share a testimonial or social proof stat.",         "placeholder": "e.g. 2,000 students enrolled",     "type": "text"},
    ],
}

# Default fallback (landing) for any unrecognised type
_DEFAULT = QUESTIONS["landing"]


# ── Schemas ───────────────────────────────────────────────────────────────────

class QuestionsRequest(BaseModel):
    website_type: str


class QuestionItem(BaseModel):
    id: str
    label: str
    placeholder: str
    type: str   # "text" | "textarea"


class QuestionsResponse(BaseModel):
    website_type: str
    questions: List[QuestionItem]


# ── Routes ───────────────────────────────────────────────────────────────────

@router.post("/questions/get", response_model=QuestionsResponse)
async def get_questions(request: QuestionsRequest):
    """Return the 6-7 personalisation questions for the chosen website type."""
    qs = QUESTIONS.get(request.website_type, _DEFAULT)
    return QuestionsResponse(
        website_type=request.website_type,
        questions=[QuestionItem(**q) for q in qs],
    )
