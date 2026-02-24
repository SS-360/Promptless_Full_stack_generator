"""
Template Engine — Ultra-Modern Hardcoded Website Templates
===========================================================
Each template is a fully functional full-stack website (React + FastAPI).
Every template has a DISTINCT visual identity, rich animations, 5-6 pages,
and 75-80+ individual files including full component libraries, hooks,
types, utils, services, and complete backend.

Templates:
  1. e-commerce  — Glassmorphism luxury retail (dark + violet + cyan)
  2. blog        — Editorial magazine with parallax (slate + amber)
  3. portfolio   — 3D card portfolio (midnight + electric green)
  4. saas        — Modern dashboard SaaS (navy + purple + white)
  5. restaurant  — Immersive dining experience (rich black + gold)
  6. corporate   — Premium authority site (deep blue + silver)
  7. agency      — Bold creative studio (neon + dark)
  8. landing     — Conversion-focused animated (coral + violet + white)
"""

from typing import Dict, Any, List
import re


def _apply_vars(template: str, vars: Dict[str, str]) -> str:
    """Replace {{VAR_NAME}} placeholders with user values."""
    for key, value in vars.items():
        template = template.replace("{{" + key + "}}", value)
    return template


def _extract_vars(
    website_type: str,
    selected_words: List[str],
    user_answers: Dict[str, str],
    expectations: str,
) -> Dict[str, str]:
    name_keys = ["name", "store_name", "blog_name", "product_name",
                 "agency_name", "company", "restaurant_name", "site_name"]
    site_name = next(
        (user_answers[k].strip() for k in name_keys if user_answers.get(k, "").strip()),
        f"My {website_type.title()}"
    )
    tagline = user_answers.get("tagline", user_answers.get("slogan", ""))
    if not tagline:
        defaults = {
            "e-commerce":  "Premium products, elevated living.",
            "blog":        "Stories that move the world.",
            "portfolio":   "Crafting digital excellence.",
            "saas":        "Software that scales with you.",
            "restaurant":  "Every bite, an experience.",
            "corporate":   "Excellence in every detail.",
            "agency":      "We build brands that matter.",
            "landing":     "The future starts here.",
        }
        tagline = defaults.get(website_type, "Built for you.")
    description = expectations or user_answers.get("description", "A great website.")
    features_str = ", ".join(selected_words) if selected_words else "modern design"
    email = user_answers.get("email", "hello@example.com")
    phone = user_answers.get("phone", "+1 (555) 000-0000")
    address = user_answers.get("address", "123 Main Street, City, Country")
    return {
        "SITE_NAME": site_name,
        "TAGLINE": tagline,
        "DESCRIPTION": description,
        "FEATURES": features_str,
        "EMAIL": email,
        "PHONE": phone,
        "ADDRESS": address,
        "WEBSITE_TYPE": website_type,
    }


# ─────────────────────────────────────────────────────────────────────────────
# SHARED CONFIG FILES (frontend config, vite, ts, tailwind, etc.)
# ─────────────────────────────────────────────────────────────────────────────

def _make_frontend_config(site_name: str, website_type: str) -> Dict[str, str]:
    return {

"frontend/index.html": f'''<!DOCTYPE html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <link rel="icon" type="image/svg+xml" href="/favicon.svg" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <meta name="description" content="{site_name} - Modern Website" />
    <title>{site_name}</title>
    <link rel="preconnect" href="https://fonts.googleapis.com" />
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800;900&family=Playfair+Display:ital,wght@0,400;0,700;1,400&family=Space+Grotesk:wght@300;400;500;600;700&display=swap" rel="stylesheet" />
  </head>
  <body>
    <div id="root"></div>
    <script type="module" src="/src/main.tsx"></script>
  </body>
</html>
''',

"frontend/public/favicon.svg": '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32">
  <rect width="32" height="32" rx="8" fill="#6366f1"/>
  <text x="16" y="22" text-anchor="middle" fill="white" font-size="18" font-family="Arial" font-weight="bold">S</text>
</svg>
''',

"frontend/package.json": '''{
  "name": "website-frontend",
  "private": true,
  "version": "1.0.0",
  "type": "module",
  "scripts": {
    "dev": "vite",
    "build": "tsc && vite build",
    "preview": "vite preview"
  },
  "dependencies": {
    "react": "^18.2.0",
    "react-dom": "^18.2.0",
    "react-router-dom": "^6.20.0",
    "axios": "^1.6.0"
  },
  "devDependencies": {
    "@types/react": "^18.2.0",
    "@types/react-dom": "^18.2.0",
    "@vitejs/plugin-react": "^4.2.0",
    "autoprefixer": "^10.4.0",
    "postcss": "^8.4.0",
    "tailwindcss": "^3.4.0",
    "typescript": "^5.2.0",
    "vite": "^5.0.0"
  }
}
''',

"frontend/vite.config.ts": '''import { defineConfig } from 'vite';
import react from '@vitejs/plugin-react';
export default defineConfig({
  plugins: [react()],
  server: { proxy: { '/api': 'http://localhost:8000' } },
  build: { outDir: 'dist' }
});
''',

"frontend/tsconfig.json": '''{
  "compilerOptions": {
    "target": "ES2020",
    "useDefineForClassFields": true,
    "lib": ["ES2020", "DOM", "DOM.Iterable"],
    "module": "ESNext",
    "skipLibCheck": true,
    "moduleResolution": "bundler",
    "allowImportingTsExtensions": true,
    "resolveJsonModule": true,
    "isolatedModules": true,
    "noEmit": true,
    "jsx": "react-jsx",
    "strict": true,
    "noUnusedLocals": false,
    "noUnusedParameters": false,
    "noFallthroughCasesInSwitch": true
  },
  "include": ["src"],
  "references": [{ "path": "./tsconfig.node.json" }]
}
''',

"frontend/tsconfig.node.json": '''{
  "compilerOptions": {
    "composite": true,
    "skipLibCheck": true,
    "module": "ESNext",
    "moduleResolution": "bundler",
    "allowSyntheticDefaultImports": true
  },
  "include": ["vite.config.ts"]
}
''',

"frontend/postcss.config.js": '''export default {
  plugins: { tailwindcss: {}, autoprefixer: {} }
};
''',

"frontend/tailwind.config.js": '''/** @type {import('tailwindcss').Config} */
export default {
  content: ["./index.html", "./src/**/*.{js,ts,jsx,tsx}"],
  theme: {
    extend: {
      fontFamily: {
        sans: ["Inter", "system-ui", "sans-serif"],
        serif: ["Playfair Display", "Georgia", "serif"],
        mono: ["Space Grotesk", "monospace"],
      },
      animation: {
        "fadeInUp": "fadeInUp 0.6s ease forwards",
        "fadeIn": "fadeIn 0.5s ease forwards",
        "slideInLeft": "slideInLeft 0.5s ease forwards",
        "slideInRight": "slideInRight 0.5s ease forwards",
        "scaleIn": "scaleIn 0.4s ease forwards",
        "float": "float 3s ease-in-out infinite",
        "shimmer": "shimmer 2s infinite",
        "gradientShift": "gradientShift 4s ease infinite",
        "pulseGlow": "pulseGlow 2s ease-in-out infinite",
      },
      keyframes: {
        fadeInUp: {
          "0%": { opacity: "0", transform: "translateY(30px)" },
          "100%": { opacity: "1", transform: "translateY(0)" },
        },
        fadeIn: {
          "0%": { opacity: "0" },
          "100%": { opacity: "1" },
        },
        slideInLeft: {
          "0%": { opacity: "0", transform: "translateX(-30px)" },
          "100%": { opacity: "1", transform: "translateX(0)" },
        },
        slideInRight: {
          "0%": { opacity: "0", transform: "translateX(30px)" },
          "100%": { opacity: "1", transform: "translateX(0)" },
        },
        scaleIn: {
          "0%": { opacity: "0", transform: "scale(0.9)" },
          "100%": { opacity: "1", transform: "scale(1)" },
        },
        float: {
          "0%, 100%": { transform: "translateY(0)" },
          "50%": { transform: "translateY(-10px)" },
        },
        shimmer: {
          "0%": { backgroundPosition: "-200% center" },
          "100%": { backgroundPosition: "200% center" },
        },
        gradientShift: {
          "0%, 100%": { backgroundPosition: "0% 50%" },
          "50%": { backgroundPosition: "100% 50%" },
        },
        pulseGlow: {
          "0%, 100%": { boxShadow: "0 0 20px rgba(99,102,241,0.3)" },
          "50%": { boxShadow: "0 0 40px rgba(99,102,241,0.6)" },
        },
      },
      backgroundImage: {
        "gradient-radial": "radial-gradient(var(--tw-gradient-stops))",
      },
      backdropBlur: { xs: "2px" },
      borderRadius: { "2xl": "1rem", "3xl": "1.5rem" },
    },
  },
  plugins: [],
};
''',

"frontend/src/main.tsx": '''import React from "react";
import ReactDOM from "react-dom/client";
import App from "./App";
import "./index.css";

ReactDOM.createRoot(document.getElementById("root")!).render(
  <React.StrictMode>
    <App />
  </React.StrictMode>
);
''',

"frontend/src/index.css": '''@tailwind base;
@tailwind components;
@tailwind utilities;

@layer base {
  * { box-sizing: border-box; margin: 0; padding: 0; }
  html { scroll-behavior: smooth; }
  body {
    font-family: "Inter", system-ui, sans-serif;
    -webkit-font-smoothing: antialiased;
    -moz-osx-font-smoothing: grayscale;
  }
  ::-webkit-scrollbar { width: 6px; }
  ::-webkit-scrollbar-track { background: #0a0a0a; }
  ::-webkit-scrollbar-thumb { background: #333; border-radius: 3px; }
  ::-webkit-scrollbar-thumb:hover { background: #555; }
}

@layer components {
  .text-gradient {
    background: linear-gradient(135deg, #6366f1, #06b6d4);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
  }
  .glass {
    background: rgba(255, 255, 255, 0.05);
    backdrop-filter: blur(12px);
    border: 1px solid rgba(255, 255, 255, 0.1);
  }
  .hover-lift {
    transition: transform 0.3s ease, box-shadow 0.3s ease;
  }
  .hover-lift:hover {
    transform: translateY(-4px);
    box-shadow: 0 20px 40px rgba(0,0,0,0.3);
  }
  .animate-delay-100 { animation-delay: 0.1s; }
  .animate-delay-200 { animation-delay: 0.2s; }
  .animate-delay-300 { animation-delay: 0.3s; }
  .animate-delay-400 { animation-delay: 0.4s; }
  .glow-violet { box-shadow: 0 0 30px rgba(139, 92, 246, 0.4); }
  .glow-cyan { box-shadow: 0 0 30px rgba(6, 182, 212, 0.4); }
}
''',

"frontend/src/types/index.ts": '''export interface Item {
  id: string;
  name: string;
  price: number;
  description: string;
  image: string;
  category?: string;
  rating?: number;
  reviews?: number;
  badge?: string;
  stock?: number;
}

export interface Testimonial {
  id: number;
  name: string;
  role: string;
  company: string;
  avatar: string;
  content: string;
  rating: number;
}

export interface BlogPost {
  id: string;
  title: string;
  excerpt: string;
  content: string;
  author: string;
  authorAvatar: string;
  date: string;
  readTime: string;
  category: string;
  image: string;
  tags: string[];
}

export interface Project {
  id: string;
  title: string;
  description: string;
  image: string;
  tags: string[];
  link?: string;
  github?: string;
  featured: boolean;
}

export interface PricingPlan {
  id: string;
  name: string;
  price: number;
  period: string;
  description: string;
  features: string[];
  cta: string;
  featured: boolean;
}

export interface ApiResponse<T> {
  data: T;
  message?: string;
  success: boolean;
}

export interface ContactForm {
  name: string;
  email: string;
  subject?: string;
  message: string;
}

export interface NewsletterForm {
  email: string;
}
''',

"frontend/src/utils/helpers.ts": '''export function formatPrice(price: number, currency = "USD"): string {
  return new Intl.NumberFormat("en-US", { style: "currency", currency }).format(price);
}

export function formatDate(date: string | Date): string {
  return new Intl.DateTimeFormat("en-US", { year: "numeric", month: "long", day: "numeric" }).format(new Date(date));
}

export function slugify(text: string): string {
  return text.toLowerCase().replace(/[^a-z0-9]+/g, "-").replace(/(^-|-$)/g, "");
}

export function truncate(text: string, length = 150): string {
  return text.length <= length ? text : text.slice(0, length).replace(/[ ]*[^ ]*$/, "") + "…";
}

export function debounce<T extends (...args: unknown[]) => unknown>(fn: T, delay = 300): (...args: Parameters<T>) => void {
  let timer: ReturnType<typeof setTimeout>;
  return (...args: Parameters<T>) => { clearTimeout(timer); timer = setTimeout(() => fn(...args), delay); };
}

export function classNames(...classes: (string | undefined | null | false)[]): string {
  return classes.filter(Boolean).join(" ");
}

export function getInitials(name: string): string {
  return name.split(" ").map(n => n[0]).slice(0, 2).join("").toUpperCase();
}

export function randomId(): string {
  return Math.random().toString(36).slice(2, 9);
}
''',

"frontend/src/utils/constants.ts": '''export const APP_NAME = "{{SITE_NAME}}";
export const APP_TAGLINE = "{{TAGLINE}}";
export const APP_EMAIL = "{{EMAIL}}";
export const APP_PHONE = "{{PHONE}}";
export const APP_ADDRESS = "{{ADDRESS}}";

export const API_BASE = "/api/v1";

export const BREAKPOINTS = {
  sm: 640,
  md: 768,
  lg: 1024,
  xl: 1280,
  "2xl": 1536,
};

export const SOCIAL_LINKS = {
  twitter: "#",
  instagram: "#",
  linkedin: "#",
  github: "#",
  facebook: "#",
};

export const ANIMATION_DURATION = {
  fast: 150,
  normal: 300,
  slow: 500,
  slower: 700,
};
''',

"frontend/src/hooks/useScrollPosition.ts": '''import { useState, useEffect } from "react";

export function useScrollPosition() {
  const [scrollY, setScrollY] = useState(0);
  const [isScrolled, setIsScrolled] = useState(false);
  const [scrollDirection, setScrollDirection] = useState<"up" | "down">("up");

  useEffect(() => {
    let lastY = window.scrollY;
    const handleScroll = () => {
      const currentY = window.scrollY;
      setScrollY(currentY);
      setIsScrolled(currentY > 50);
      setScrollDirection(currentY > lastY ? "down" : "up");
      lastY = currentY;
    };
    window.addEventListener("scroll", handleScroll, { passive: true });
    return () => window.removeEventListener("scroll", handleScroll);
  }, []);

  return { scrollY, isScrolled, scrollDirection };
}
''',

"frontend/src/hooks/useIntersectionObserver.ts": '''import { useEffect, useRef, useState } from "react";

export function useIntersectionObserver(options?: IntersectionObserverInit) {
  const ref = useRef<HTMLElement>(null);
  const [isIntersecting, setIsIntersecting] = useState(false);

  useEffect(() => {
    const observer = new IntersectionObserver(([entry]) => {
      if (entry.isIntersecting) {
        setIsIntersecting(true);
        observer.disconnect();
      }
    }, { threshold: 0.1, ...options });

    if (ref.current) observer.observe(ref.current);
    return () => observer.disconnect();
  }, []);

  return { ref, isIntersecting };
}
''',

"frontend/src/hooks/useLocalStorage.ts": '''import { useState, useCallback } from "react";

export function useLocalStorage<T>(key: string, initialValue: T) {
  const [storedValue, setStoredValue] = useState<T>(() => {
    try {
      const item = window.localStorage.getItem(key);
      return item ? JSON.parse(item) : initialValue;
    } catch {
      return initialValue;
    }
  });

  const setValue = useCallback((value: T | ((val: T) => T)) => {
    try {
      const valueToStore = value instanceof Function ? value(storedValue) : value;
      setStoredValue(valueToStore);
      window.localStorage.setItem(key, JSON.stringify(valueToStore));
    } catch (error) {
      console.error(error);
    }
  }, [key, storedValue]);

  return [storedValue, setValue] as const;
}
''',

"frontend/src/hooks/useApi.ts": '''import { useState, useCallback } from "react";
import axios from "axios";

interface UseApiState<T> {
  data: T | null;
  loading: boolean;
  error: string | null;
}

export function useApi<T>() {
  const [state, setState] = useState<UseApiState<T>>({ data: null, loading: false, error: null });

  const execute = useCallback(async (url: string, options?: { method?: string; body?: unknown }) => {
    setState(s => ({ ...s, loading: true, error: null }));
    try {
      const res = await axios({
        url,
        method: options?.method || "GET",
        data: options?.body,
        headers: { "Content-Type": "application/json" },
      });
      setState({ data: res.data, loading: false, error: null });
      return res.data;
    } catch (err: unknown) {
      const msg = (err as { response?: { data?: { detail?: string } }; message?: string })?.response?.data?.detail || "An error occurred";
      setState(s => ({ ...s, loading: false, error: msg }));
      throw err;
    }
  }, []);

  return { ...state, execute };
}
''',

"frontend/src/hooks/useMediaQuery.ts": '''import { useState, useEffect } from "react";

export function useMediaQuery(query: string): boolean {
  const [matches, setMatches] = useState(false);
  useEffect(() => {
    const mq = window.matchMedia(query);
    setMatches(mq.matches);
    const handler = (e: MediaQueryListEvent) => setMatches(e.matches);
    mq.addEventListener("change", handler);
    return () => mq.removeEventListener("change", handler);
  }, [query]);
  return matches;
}

export const useIsMobile = () => useMediaQuery("(max-width: 767px)");
export const useIsTablet = () => useMediaQuery("(max-width: 1023px)");
export const useIsDesktop = () => useMediaQuery("(min-width: 1024px)");
''',

"frontend/src/contexts/AppContext.tsx": '''import React, { createContext, useContext, useState, useCallback, ReactNode } from "react";

interface AppState {
  theme: "dark" | "light";
  sidebarOpen: boolean;
  loading: boolean;
  notification: { message: string; type: "success" | "error" | "info" } | null;
}

interface AppContextType extends AppState {
  toggleTheme: () => void;
  setSidebarOpen: (v: boolean) => void;
  setLoading: (v: boolean) => void;
  showNotification: (message: string, type?: "success" | "error" | "info") => void;
  hideNotification: () => void;
}

const AppContext = createContext<AppContextType | null>(null);

export function AppProvider({ children }: { children: ReactNode }) {
  const [state, setState] = useState<AppState>({
    theme: "dark",
    sidebarOpen: false,
    loading: false,
    notification: null,
  });

  const toggleTheme = useCallback(() =>
    setState(s => ({ ...s, theme: s.theme === "dark" ? "light" : "dark" })), []);
  const setSidebarOpen = useCallback((v: boolean) =>
    setState(s => ({ ...s, sidebarOpen: v })), []);
  const setLoading = useCallback((v: boolean) =>
    setState(s => ({ ...s, loading: v })), []);
  const showNotification = useCallback((message: string, type: "success" | "error" | "info" = "info") => {
    setState(s => ({ ...s, notification: { message, type } }));
    setTimeout(() => setState(s => ({ ...s, notification: null })), 4000);
  }, []);
  const hideNotification = useCallback(() =>
    setState(s => ({ ...s, notification: null })), []);

  return (
    <AppContext.Provider value={{ ...state, toggleTheme, setSidebarOpen, setLoading, showNotification, hideNotification }}>
      {children}
    </AppContext.Provider>
  );
}

export function useApp() {
  const ctx = useContext(AppContext);
  if (!ctx) throw new Error("useApp must be used within AppProvider");
  return ctx;
}
''',

"frontend/src/services/api.ts": '''import axios from "axios";

const api = axios.create({
  baseURL: "/api/v1",
  headers: { "Content-Type": "application/json" },
  timeout: 10000,
});

api.interceptors.response.use(
  res => res,
  err => {
    const msg = err.response?.data?.detail || err.message || "Request failed";
    return Promise.reject(new Error(msg));
  }
);

export const contactService = {
  send: (data: { name: string; email: string; subject?: string; message: string }) =>
    api.post("/contact", data),
};

export const newsletterService = {
  subscribe: (email: string) => api.post("/newsletter/subscribe", { email }),
};

export const productsService = {
  getAll: (params?: { category?: string; limit?: number }) =>
    api.get("/products", { params }),
  getById: (id: string) => api.get(`/products/${id}`),
};

export const postsService = {
  getAll: (params?: { category?: string; limit?: number }) =>
    api.get("/posts", { params }),
  getById: (id: string) => api.get(`/posts/${id}`),
};

export default api;
''',

"frontend/src/components/layout/SEO.tsx": '''import { useEffect } from "react";

interface SEOProps {
  title?: string;
  description?: string;
  image?: string;
}

export default function SEO({ title, description, image }: SEOProps) {
  useEffect(() => {
    const siteTitle = "{{SITE_NAME}}";
    document.title = title ? `${title} | ${siteTitle}` : siteTitle;
    if (description) {
      let meta = document.querySelector('meta[name="description"]');
      if (!meta) {
        meta = document.createElement("meta");
        (meta as HTMLMetaElement).name = "description";
        document.head.appendChild(meta);
      }
      (meta as HTMLMetaElement).content = description;
    }
  }, [title, description, image]);
  return null;
}
''',

"frontend/src/components/layout/ScrollToTop.tsx": '''import { useEffect } from "react";
import { useLocation } from "react-router-dom";

export default function ScrollToTop() {
  const { pathname } = useLocation();
  useEffect(() => { window.scrollTo({ top: 0, behavior: "smooth" }); }, [pathname]);
  return null;
}
''',

"frontend/src/components/layout/PageTransition.tsx": '''import React, { useEffect, useState, ReactNode } from "react";
import { useLocation } from "react-router-dom";

export default function PageTransition({ children }: { children: ReactNode }) {
  const location = useLocation();
  const [visible, setVisible] = useState(true);

  useEffect(() => {
    setVisible(false);
    const t = setTimeout(() => setVisible(true), 50);
    return () => clearTimeout(t);
  }, [location.pathname]);

  return (
    <div
      style={{
        opacity: visible ? 1 : 0,
        transform: visible ? "translateY(0)" : "translateY(10px)",
        transition: "opacity 0.4s ease, transform 0.4s ease",
      }}
    >
      {children}
    </div>
  );
}
''',

"frontend/src/components/ui/Button.tsx": '''import React, { ButtonHTMLAttributes, ReactNode } from "react";
import { classNames } from "../../utils/helpers";
import LoadingSpinner from "./LoadingSpinner";

interface ButtonProps extends ButtonHTMLAttributes<HTMLButtonElement> {
  variant?: "primary" | "secondary" | "outline" | "ghost" | "danger";
  size?: "sm" | "md" | "lg";
  loading?: boolean;
  children: ReactNode;
  className?: string;
}

const variants = {
  primary: "bg-gradient-to-r from-violet-600 to-cyan-600 text-white hover:opacity-90 shadow-lg",
  secondary: "bg-white/10 text-white hover:bg-white/20 border border-white/20",
  outline: "border border-current text-current hover:bg-current hover:text-black transition-all",
  ghost: "text-gray-400 hover:text-white hover:bg-white/10",
  danger: "bg-red-600 text-white hover:bg-red-700",
};

const sizes = {
  sm: "px-4 py-2 text-sm",
  md: "px-6 py-3 text-sm",
  lg: "px-8 py-4 text-base",
};

export default function Button({ variant = "primary", size = "md", loading, children, className, disabled, ...props }: ButtonProps) {
  return (
    <button
      className={classNames(
        "inline-flex items-center justify-center gap-2 rounded-xl font-semibold transition-all duration-200 focus:outline-none focus:ring-2 focus:ring-violet-500 focus:ring-offset-2 focus:ring-offset-transparent disabled:opacity-50 disabled:cursor-not-allowed",
        variants[variant],
        sizes[size],
        className,
      )}
      disabled={disabled || loading}
      {...props}
    >
      {loading && <LoadingSpinner size="sm" />}
      {children}
    </button>
  );
}
''',

"frontend/src/components/ui/Badge.tsx": '''import React, { ReactNode } from "react";
import { classNames } from "../../utils/helpers";

interface BadgeProps {
  children: ReactNode;
  variant?: "primary" | "success" | "warning" | "danger" | "info" | "neutral";
  size?: "sm" | "md";
  className?: string;
}

const variants = {
  primary: "bg-violet-500/20 text-violet-400 border-violet-500/30",
  success: "bg-emerald-500/20 text-emerald-400 border-emerald-500/30",
  warning: "bg-amber-500/20 text-amber-400 border-amber-500/30",
  danger: "bg-red-500/20 text-red-400 border-red-500/30",
  info: "bg-cyan-500/20 text-cyan-400 border-cyan-500/30",
  neutral: "bg-gray-500/20 text-gray-400 border-gray-500/30",
};

const sizes = { sm: "px-2 py-0.5 text-xs", md: "px-3 py-1 text-xs" };

export default function Badge({ children, variant = "primary", size = "md", className }: BadgeProps) {
  return (
    <span className={classNames(
      "inline-flex items-center rounded-full border font-medium tracking-wide",
      variants[variant], sizes[size], className
    )}>
      {children}
    </span>
  );
}
''',

"frontend/src/components/ui/LoadingSpinner.tsx": '''import React from "react";
import { classNames } from "../../utils/helpers";

interface SpinnerProps {
  size?: "sm" | "md" | "lg" | "xl";
  color?: string;
  className?: string;
}

const sizes = {
  sm: "w-4 h-4 border-2",
  md: "w-8 h-8 border-2",
  lg: "w-12 h-12 border-3",
  xl: "w-16 h-16 border-4",
};

export default function LoadingSpinner({ size = "md", color = "violet", className }: SpinnerProps) {
  return (
    <div
      className={classNames(
        "rounded-full border-transparent animate-spin",
        sizes[size],
        `border-t-${color}-500`,
        className
      )}
      role="status"
      aria-label="Loading"
    />
  );
}

export function PageLoader() {
  return (
    <div className="fixed inset-0 bg-black/80 backdrop-blur-sm flex items-center justify-center z-50">
      <div className="text-center">
        <LoadingSpinner size="xl" />
        <p className="text-gray-400 mt-4 text-sm">Loading...</p>
      </div>
    </div>
  );
}
''',

"frontend/src/components/ui/Toast.tsx": '''import React, { useEffect } from "react";
import { classNames } from "../../utils/helpers";

interface ToastProps {
  message: string;
  type?: "success" | "error" | "info";
  onClose: () => void;
  duration?: number;
}

const icons = {
  success: "✓",
  error: "✕",
  info: "ℹ",
};

const styles = {
  success: "bg-emerald-500/20 border-emerald-500/30 text-emerald-400",
  error: "bg-red-500/20 border-red-500/30 text-red-400",
  info: "bg-blue-500/20 border-blue-500/30 text-blue-400",
};

export default function Toast({ message, type = "info", onClose, duration = 4000 }: ToastProps) {
  useEffect(() => {
    const t = setTimeout(onClose, duration);
    return () => clearTimeout(t);
  }, [onClose, duration]);

  return (
    <div className="fixed top-6 right-6 z-50 animate-slideInRight">
      <div className={classNames(
        "flex items-center gap-3 px-5 py-4 rounded-xl border backdrop-blur-sm shadow-xl max-w-sm",
        styles[type]
      )}>
        <span className="font-bold text-lg">{icons[type]}</span>
        <p className="text-sm font-medium">{message}</p>
        <button onClick={onClose} className="ml-2 opacity-60 hover:opacity-100 text-lg leading-none">&times;</button>
      </div>
    </div>
  );
}
''',

"frontend/src/components/ui/StarRating.tsx": '''import React from "react";

interface StarRatingProps {
  rating: number;
  max?: number;
  size?: "sm" | "md" | "lg";
}

export default function StarRating({ rating, max = 5, size = "md" }: StarRatingProps) {
  const sizes = { sm: "text-sm", md: "text-base", lg: "text-xl" };
  return (
    <div className={`flex gap-0.5 ${sizes[size]}`} aria-label={`${rating} out of ${max} stars`}>
      {Array.from({ length: max }, (_, i) => {
        const filled = i + 1 <= rating;
        const half = !filled && i + 0.5 <= rating;
        return (
          <span key={i} className={filled || half ? "text-amber-400" : "text-gray-600"}>
            {half ? "½" : "★"}
          </span>
        );
      })}
    </div>
  );
}
''',

"frontend/src/components/ui/Input.tsx": '''import React, { InputHTMLAttributes } from "react";
import { classNames } from "../../utils/helpers";

interface InputProps extends InputHTMLAttributes<HTMLInputElement> {
  label?: string;
  error?: string;
  hint?: string;
  fullWidth?: boolean;
}

export default function Input({ label, error, hint, fullWidth = true, className, id, ...props }: InputProps) {
  const inputId = id || `input-${Math.random().toString(36).slice(2, 7)}`;
  return (
    <div className={classNames("flex flex-col gap-1.5", fullWidth && "w-full")}>
      {label && (
        <label htmlFor={inputId} className="text-sm font-medium text-gray-300">
          {label}
          {props.required && <span className="text-red-400 ml-1">*</span>}
        </label>
      )}
      <input
        id={inputId}
        className={classNames(
          "px-4 py-3 rounded-xl bg-white/5 border transition-all focus:outline-none focus:ring-2",
          error
            ? "border-red-500/50 focus:border-red-500 focus:ring-red-500/30"
            : "border-white/10 focus:border-violet-500 focus:ring-violet-500/30",
          "text-white placeholder-gray-500 text-sm",
          className,
        )}
        {...props}
      />
      {error && <p className="text-red-400 text-xs">{error}</p>}
      {hint && !error && <p className="text-gray-500 text-xs">{hint}</p>}
    </div>
  );
}
''',

"frontend/src/components/ui/Textarea.tsx": '''import React, { TextareaHTMLAttributes } from "react";
import { classNames } from "../../utils/helpers";

interface TextareaProps extends TextareaHTMLAttributes<HTMLTextAreaElement> {
  label?: string;
  error?: string;
  fullWidth?: boolean;
}

export default function Textarea({ label, error, fullWidth = true, className, id, ...props }: TextareaProps) {
  const inputId = id || `textarea-${Math.random().toString(36).slice(2, 7)}`;
  return (
    <div className={classNames("flex flex-col gap-1.5", fullWidth && "w-full")}>
      {label && (
        <label htmlFor={inputId} className="text-sm font-medium text-gray-300">
          {label}
          {props.required && <span className="text-red-400 ml-1">*</span>}
        </label>
      )}
      <textarea
        id={inputId}
        rows={4}
        className={classNames(
          "px-4 py-3 rounded-xl bg-white/5 border transition-all focus:outline-none focus:ring-2 resize-none",
          error
            ? "border-red-500/50 focus:border-red-500 focus:ring-red-500/30"
            : "border-white/10 focus:border-violet-500 focus:ring-violet-500/30",
          "text-white placeholder-gray-500 text-sm",
          className,
        )}
        {...props}
      />
      {error && <p className="text-red-400 text-xs">{error}</p>}
    </div>
  );
}
''',

"frontend/src/components/ui/Card.tsx": '''import React, { ReactNode } from "react";
import { classNames } from "../../utils/helpers";

interface CardProps {
  children: ReactNode;
  className?: string;
  hover?: boolean;
  glass?: boolean;
  padding?: "none" | "sm" | "md" | "lg";
}

const paddings = { none: "", sm: "p-4", md: "p-6", lg: "p-8" };

export default function Card({ children, className, hover = false, glass = false, padding = "md" }: CardProps) {
  return (
    <div
      className={classNames(
        "rounded-2xl border",
        glass
          ? "bg-white/5 backdrop-blur-sm border-white/10"
          : "bg-white/3 border-white/5",
        hover && "hover-lift hover:border-violet-500/30 transition-all cursor-pointer",
        paddings[padding],
        className,
      )}
    >
      {children}
    </div>
  );
}
''',

"frontend/src/components/ui/Modal.tsx": '''import React, { ReactNode, useEffect } from "react";
import { classNames } from "../../utils/helpers";

interface ModalProps {
  isOpen: boolean;
  onClose: () => void;
  title?: string;
  children: ReactNode;
  size?: "sm" | "md" | "lg" | "xl";
}

const sizes = { sm: "max-w-sm", md: "max-w-lg", lg: "max-w-2xl", xl: "max-w-4xl" };

export default function Modal({ isOpen, onClose, title, children, size = "md" }: ModalProps) {
  useEffect(() => {
    const handler = (e: KeyboardEvent) => { if (e.key === "Escape") onClose(); };
    if (isOpen) document.addEventListener("keydown", handler);
    return () => document.removeEventListener("keydown", handler);
  }, [isOpen, onClose]);

  if (!isOpen) return null;

  return (
    <div className="fixed inset-0 z-50 flex items-center justify-center p-4" role="dialog" aria-modal="true">
      <div className="absolute inset-0 bg-black/70 backdrop-blur-sm" onClick={onClose} />
      <div className={classNames("relative w-full bg-gray-900 border border-white/10 rounded-2xl shadow-2xl animate-scaleIn", sizes[size])}>
        {title && (
          <div className="flex items-center justify-between p-6 border-b border-white/10">
            <h2 className="text-white font-semibold text-lg">{title}</h2>
            <button onClick={onClose} className="text-gray-400 hover:text-white transition-colors text-2xl leading-none">&times;</button>
          </div>
        )}
        <div className="p-6">{children}</div>
      </div>
    </div>
  );
}
''',

"frontend/src/components/sections/AnimatedCounter.tsx": '''import React, { useEffect, useRef, useState } from "react";

interface CounterProps {
  end: number;
  duration?: number;
  prefix?: string;
  suffix?: string;
  decimals?: number;
}

export default function AnimatedCounter({ end, duration = 2000, prefix = "", suffix = "", decimals = 0 }: CounterProps) {
  const [count, setCount] = useState(0);
  const ref = useRef<HTMLSpanElement>(null);
  const started = useRef(false);

  useEffect(() => {
    const observer = new IntersectionObserver(([entry]) => {
      if (entry.isIntersecting && !started.current) {
        started.current = true;
        const startTime = performance.now();
        const animate = (time: number) => {
          const progress = Math.min((time - startTime) / duration, 1);
          const eased = 1 - Math.pow(1 - progress, 3);
          setCount(Math.round(eased * end * Math.pow(10, decimals)) / Math.pow(10, decimals));
          if (progress < 1) requestAnimationFrame(animate);
        };
        requestAnimationFrame(animate);
        observer.disconnect();
      }
    }, { threshold: 0.5 });
    if (ref.current) observer.observe(ref.current);
    return () => observer.disconnect();
  }, [end, duration, decimals]);

  return (
    <span ref={ref}>
      {prefix}{count.toFixed(decimals)}{suffix}
    </span>
  );
}
''',

"frontend/src/components/sections/TestimonialCard.tsx": '''import React from "react";
import { Testimonial } from "../../types";
import StarRating from "../ui/StarRating";
import Card from "../ui/Card";

interface TestimonialCardProps {
  testimonial: Testimonial;
}

export default function TestimonialCard({ testimonial }: TestimonialCardProps) {
  return (
    <Card hover glass className="flex flex-col gap-4">
      <div className="flex items-start justify-between">
        <StarRating rating={testimonial.rating} />
        <span className="text-violet-400 text-4xl opacity-30 font-serif leading-none">"</span>
      </div>
      <p className="text-gray-300 text-sm leading-relaxed flex-1">"{testimonial.content}"</p>
      <div className="flex items-center gap-3 pt-4 border-t border-white/5">
        <img
          src={testimonial.avatar}
          alt={testimonial.name}
          className="w-10 h-10 rounded-full object-cover ring-2 ring-violet-500/30"
        />
        <div>
          <p className="text-white font-semibold text-sm">{testimonial.name}</p>
          <p className="text-gray-500 text-xs">{testimonial.role} at {testimonial.company}</p>
        </div>
      </div>
    </Card>
  );
}
''',

"frontend/src/components/sections/NewsletterSection.tsx": '''import React, { useState } from "react";
import Button from "../ui/Button";
import Toast from "../ui/Toast";

export default function NewsletterSection() {
  const [email, setEmail] = useState("");
  const [loading, setLoading] = useState(false);
  const [toast, setToast] = useState<{ message: string; type: "success" | "error" } | null>(null);

  const submit = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!email) return;
    setLoading(true);
    try {
      const r = await fetch("/api/v1/newsletter/subscribe", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ email }),
      });
      const d = await r.json();
      setToast({ message: d.message || (r.ok ? "Subscribed!" : "Error"), type: r.ok ? "success" : "error" });
      if (r.ok) setEmail("");
    } catch {
      setToast({ message: "Network error", type: "error" });
    } finally {
      setLoading(false);
    }
  };

  return (
    <section className="py-20 px-6">
      {toast && <Toast message={toast.message} type={toast.type} onClose={() => setToast(null)} />}
      <div className="max-w-2xl mx-auto text-center">
        <div className="inline-flex items-center gap-2 px-4 py-2 rounded-full bg-violet-500/10 border border-violet-500/20 text-violet-400 text-sm mb-6">
          <span>📬</span> Newsletter
        </div>
        <h2 className="text-3xl md:text-4xl font-bold text-white mb-4">Stay in the loop</h2>
        <p className="text-gray-400 mb-8">Get the latest updates delivered straight to your inbox.</p>
        <form onSubmit={submit} className="flex flex-col sm:flex-row gap-3">
          <input
            type="email"
            value={email}
            onChange={e => setEmail(e.target.value)}
            placeholder="Enter your email"
            required
            className="flex-1 px-5 py-3 rounded-xl bg-white/5 border border-white/10 text-white placeholder-gray-500 focus:outline-none focus:border-violet-500 focus:ring-2 focus:ring-violet-500/30"
          />
          <Button type="submit" loading={loading}>Subscribe</Button>
        </form>
        <p className="text-gray-600 text-xs mt-4">No spam, unsubscribe anytime.</p>
      </div>
    </section>
  );
}
''',

}


def _make_backend(website_type: str, site_name: str, selected_words: List[str]) -> Dict[str, str]:
    features = ", ".join(selected_words) if selected_words else "modern design"
    return {

"backend/requirements.txt": '''fastapi==0.104.1
uvicorn[standard]==0.24.0
python-multipart==0.0.6
pydantic==2.4.2
pydantic-settings==2.0.3
python-jose[cryptography]==3.3.0
passlib[bcrypt]==1.7.4
email-validator==2.1.0
httpx==0.25.1
aiofiles==23.2.1
''',

"backend/main.py": f'''from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pathlib import Path
import os

app = FastAPI(title="{site_name} API", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

from routers import contact, newsletter, items

app.include_router(contact.router, prefix="/api/v1")
app.include_router(newsletter.router, prefix="/api/v1")
app.include_router(items.router, prefix="/api/v1")

static_dir = Path("../frontend/dist")
if static_dir.exists():
    app.mount("/assets", StaticFiles(directory=str(static_dir / "assets")), name="assets")

    @app.get("/{{path:path}}")
    async def serve_spa(path: str):
        index = static_dir / "index.html"
        return FileResponse(str(index))

@app.get("/api/v1/health")
async def health():
    return {{"status": "ok", "site": "{site_name}"}}
''',

"backend/routers/__init__.py": """""",

"backend/routers/contact.py": '''from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, EmailStr
import logging

logger = logging.getLogger(__name__)
router = APIRouter(tags=["contact"])

class ContactRequest(BaseModel):
    name: str
    email: EmailStr
    subject: str = "Contact Form Submission"
    message: str

@router.post("/contact")
async def send_contact(req: ContactRequest):
    logger.info(f"Contact from {req.email}: {req.subject}")
    # In production, integrate SendGrid/SES/SMTP here
    return {
        "success": True,
        "message": f"Thank you {req.name}! We received your message and will respond to {req.email} shortly."
    }
''',

"backend/routers/newsletter.py": '''from fastapi import APIRouter
from pydantic import BaseModel, EmailStr
import logging

logger = logging.getLogger(__name__)
router = APIRouter(tags=["newsletter"])

subscribers: set = set()

class NewsletterRequest(BaseModel):
    email: EmailStr

@router.post("/newsletter/subscribe")
async def subscribe(req: NewsletterRequest):
    if req.email in subscribers:
        return {"success": True, "message": "You are already subscribed!"}
    subscribers.add(req.email)
    logger.info(f"New subscriber: {req.email}")
    return {"success": True, "message": "Successfully subscribed! Welcome aboard."}

@router.delete("/newsletter/unsubscribe")
async def unsubscribe(req: NewsletterRequest):
    subscribers.discard(req.email)
    return {"success": True, "message": "You have been unsubscribed."}
''',

f"backend/routers/items.py": f'''from fastapi import APIRouter, Query
from typing import Optional
import random

router = APIRouter(tags=["items"])

# Sample data - replace with real database in production
SAMPLE_ITEMS = [
    {{"id": "1", "name": "Premium Collection Alpha", "price": 149.99, "description": "Exceptional quality craftsmanship.", "image": "https://images.unsplash.com/photo-1523275335684-37898b6baf30?w=500&q=80", "category": "featured", "rating": 4.9, "reviews": 128, "badge": "BESTSELLER"}},
    {{"id": "2", "name": "Elite Series Pro", "price": 249.99, "description": "Professional grade excellence.", "image": "https://images.unsplash.com/photo-1526170375885-4d8ecf77b99f?w=500&q=80", "category": "new", "rating": 4.8, "reviews": 96, "badge": "NEW"}},
    {{"id": "3", "name": "Signature Edition", "price": 329.99, "description": "Limited edition masterpiece.", "image": "https://images.unsplash.com/photo-1491553895911-0055eca6402d?w=500&q=80", "category": "limited", "rating": 5.0, "reviews": 64, "badge": "LIMITED"}},
    {{"id": "4", "name": "Classic Collection", "price": 89.99, "description": "Timeless design, modern quality.", "image": "https://images.unsplash.com/photo-1542291026-7eec264c27ff?w=500&q=80", "category": "classic", "rating": 4.7, "reviews": 215}},
    {{"id": "5", "name": "Urban Series", "price": 179.99, "description": "Designed for city life.", "image": "https://images.unsplash.com/photo-1585386959984-a4155224a1ad?w=500&q=80", "category": "urban", "rating": 4.6, "reviews": 183}},
    {{"id": "6", "name": "Exclusive Bundle", "price": 399.99, "description": "Complete premium experience.", "image": "https://images.unsplash.com/photo-1548036328-c9fa89d128fa?w=500&q=80", "category": "bundle", "rating": 4.9, "reviews": 47, "badge": "EXCLUSIVE"}},
]

@router.get("/products")
async def get_products(category: Optional[str] = None, limit: int = Query(default=12, le=50)):
    items = SAMPLE_ITEMS
    if category:
        items = [i for i in items if i.get("category") == category]
    return {{"items": items[:limit], "total": len(items)}}

@router.get("/products/{{item_id}}")
async def get_product(item_id: str):
    item = next((i for i in SAMPLE_ITEMS if i["id"] == item_id), None)
    if not item:
        from fastapi import HTTPException
        raise HTTPException(status_code=404, detail="Product not found")
    related = [i for i in SAMPLE_ITEMS if i["id"] != item_id][:3]
    return {{"item": item, "related": related}}

@router.get("/posts")
async def get_posts(category: Optional[str] = None, limit: int = Query(default=10, le=50)):
    posts = [
        {{"id": "1", "title": "The Future of Design Systems", "excerpt": "Exploring how modern design systems are shaping digital experiences.", "author": "Alex Chen", "authorAvatar": "https://images.unsplash.com/photo-1535713875002-d1d0cf377fde?w=80&q=80", "date": "2024-01-15", "readTime": "5 min read", "category": "Design", "image": "https://images.unsplash.com/photo-1558655146-d09347e92766?w=800&q=80", "tags": ["design", "ui", "systems"]}},
        {{"id": "2", "title": "Building Scalable React Applications", "excerpt": "Best practices for structuring large-scale React projects.", "author": "Sarah Kim", "authorAvatar": "https://images.unsplash.com/photo-1494790108377-be9c29b29330?w=80&q=80", "date": "2024-01-10", "readTime": "8 min read", "category": "Development", "image": "https://images.unsplash.com/photo-1633356122544-f134324a6cee?w=800&q=80", "tags": ["react", "javascript", "architecture"]}},
        {{"id": "3", "title": "The Art of Minimalist Typography", "excerpt": "How less can be more when it comes to type design.", "author": "James Park", "authorAvatar": "https://images.unsplash.com/photo-1507003211169-0a1dd7228f2d?w=80&q=80", "date": "2024-01-05", "readTime": "4 min read", "category": "Typography", "image": "https://images.unsplash.com/photo-1502101872923-d48509bff386?w=800&q=80", "tags": ["typography", "design", "minimalism"]}},
    ]
    return {{"posts": posts[:limit], "total": len(posts)}}

@router.get("/posts/{{post_id}}")
async def get_post(post_id: str):
    post = {{"id": post_id, "title": "Sample Post Title", "content": "<p>Full post content would be here.</p>", "author": "Author Name", "date": "2024-01-01", "readTime": "5 min read", "category": "General", "image": "https://images.unsplash.com/photo-1558655146-d09347e92766?w=800&q=80", "tags": ["general"]}}
    return {{"post": post}}
''',

"backend/models/__init__.py": "",

"backend/models/schemas.py": '''from pydantic import BaseModel, EmailStr
from typing import Optional, List
from datetime import datetime

class ContactCreate(BaseModel):
    name: str
    email: EmailStr
    subject: Optional[str] = None
    message: str

class NewsletterCreate(BaseModel):
    email: EmailStr

class ItemResponse(BaseModel):
    id: str
    name: str
    price: float
    description: str
    image: str
    category: Optional[str] = None
    rating: Optional[float] = None
    reviews: Optional[int] = None
    badge: Optional[str] = None

class PostResponse(BaseModel):
    id: str
    title: str
    excerpt: str
    author: str
    date: str
    readTime: str
    category: str
    image: str
    tags: List[str]
''',

"backend/core/__init__.py": "",

"backend/core/config.py": f'''from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    APP_NAME: str = "{site_name}"
    APP_VERSION: str = "1.0.0"
    DEBUG: bool = True
    ALLOWED_ORIGINS: list = ["http://localhost:3000", "http://localhost:5173"]
    
    class Config:
        env_file = ".env"

settings = Settings()
''',

"backend/.env.example": f'''# {site_name} Environment Configuration
APP_NAME={site_name}
DEBUG=true

# Email (SendGrid, SMTP, etc.)
SMTP_HOST=smtp.gmail.com
SMTP_PORT=587
SMTP_USER=your@email.com
SMTP_PASS=your_password

# Database (optional)
DATABASE_URL=sqlite:///./app.db
''',

"backend/run.py": '''import uvicorn
import sys
import os

sys.path.insert(0, os.path.dirname(__file__))

if __name__ == "__main__":
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=True,
        log_level="info"
    )
''',

"README.md": f'''# {site_name}

A modern, full-stack website with React frontend and FastAPI backend.

## 🚀 Quick Start

### Backend
```bash
cd backend
pip install -r requirements.txt
python run.py
```

### Frontend
```bash
cd frontend
npm install
npm run dev
```

Open http://localhost:5173

## 📁 Project Structure

```
├── frontend/          # React + TypeScript + Tailwind CSS
│   └── src/
│       ├── pages/     # Page components
│       ├── components/# Reusable UI components
│       ├── hooks/     # Custom React hooks
│       ├── contexts/  # React contexts
│       ├── services/  # API services
│       ├── types/     # TypeScript types
│       └── utils/     # Utility functions
└── backend/           # FastAPI Python backend
    ├── routers/       # API route handlers
    ├── models/        # Pydantic schemas
    └── core/          # Config & utilities
```

## 🛠 Tech Stack

- **Frontend**: React 18, TypeScript, Vite, Tailwind CSS, React Router
- **Backend**: FastAPI, Python, Uvicorn
- **Features**: {features}

## 🌐 API Endpoints

- `GET /api/v1/health` — Health check
- `POST /api/v1/contact` — Contact form
- `POST /api/v1/newsletter/subscribe` — Newsletter
- `GET /api/v1/products` — Products list
- `GET /api/v1/posts` — Blog posts
''',

".gitignore": '''node_modules/
dist/
.env
__pycache__/
*.pyc
.pytest_cache/
*.egg-info/
.venv/
venv/
''',

"backend/utils/__init__.py": "",

"backend/utils/email.py": '''"""Email utility - integrate with SendGrid, SES, or SMTP."""
import logging

logger = logging.getLogger(__name__)

async def send_email(to: str, subject: str, body: str, from_email: str = "noreply@example.com") -> bool:
    """Send an email. Replace with real implementation."""
    logger.info(f"Email to {to}: {subject}")
    # Example SendGrid integration:
    # import sendgrid
    # sg = sendgrid.SendGridAPIClient(api_key=os.environ.get("SENDGRID_API_KEY"))
    # message = Mail(from_email=from_email, to_emails=to, subject=subject, html_content=body)
    # sg.send(message)
    return True

async def send_contact_notification(name: str, email: str, message: str) -> bool:
    """Send a contact form notification to site admin."""
    body = f"<p>New contact from <strong>{name}</strong> ({email}):</p><p>{message}</p>"
    return await send_email("admin@example.com", f"New Contact: {name}", body)
''',

"backend/utils/validators.py": '''"""Input validation utilities."""
import re

def is_valid_email(email: str) -> bool:
    pattern = r"^[a-zA-Z0-9._%+\-]+@[a-zA-Z0-9.\-]+[.][a-zA-Z]{2,}$"
    return bool(re.match(pattern, email))

def sanitize_string(value: str, max_length: int = 500) -> str:
    return value.strip()[:max_length]

def is_valid_phone(phone: str) -> bool:
    cleaned = re.sub(r"[^\d+\-\s()]", "", phone)
    return 7 <= len(re.sub(r"[^\d]", "", cleaned)) <= 15
''',

"backend/middleware/__init__.py": "",

"backend/middleware/rate_limit.py": '''"""Simple rate limiting middleware."""
from fastapi import Request, HTTPException
from collections import defaultdict
from datetime import datetime, timedelta
import asyncio

request_counts: dict = defaultdict(list)

async def rate_limit_middleware(request: Request, call_next):
    """Allow 60 requests per minute per IP."""
    client_ip = request.client.host if request.client else "unknown"
    now = datetime.now()
    minute_ago = now - timedelta(minutes=1)
    request_counts[client_ip] = [t for t in request_counts[client_ip] if t > minute_ago]
    if len(request_counts[client_ip]) >= 60:
        raise HTTPException(status_code=429, detail="Too many requests. Please try again later.")
    request_counts[client_ip].append(now)
    return await call_next(request)
''',

"frontend/src/components/ui/Select.tsx": '''import React, { SelectHTMLAttributes } from "react";
import { classNames } from "../../utils/helpers";

interface SelectProps extends SelectHTMLAttributes<HTMLSelectElement> {
  label?: string;
  error?: string;
  options: { value: string; label: string }[];
  fullWidth?: boolean;
}

export default function Select({ label, error, options, fullWidth = true, className, id, ...props }: SelectProps) {
  const selectId = id || `select-${Math.random().toString(36).slice(2, 7)}`;
  return (
    <div className={classNames("flex flex-col gap-1.5", fullWidth && "w-full")}>
      {label && <label htmlFor={selectId} className="text-sm font-medium text-gray-300">{label}</label>}
      <select
        id={selectId}
        className={classNames(
          "px-4 py-3 rounded-xl bg-white/5 border transition-all focus:outline-none focus:ring-2",
          error ? "border-red-500/50 focus:border-red-500 focus:ring-red-500/30" : "border-white/10 focus:border-violet-500 focus:ring-violet-500/30",
          "text-white text-sm",
          className,
        )}
        {...props}
      >
        {options.map(opt => <option key={opt.value} value={opt.value}>{opt.label}</option>)}
      </select>
      {error && <p className="text-red-400 text-xs">{error}</p>}
    </div>
  );
}
''',

"frontend/src/components/ui/Skeleton.tsx": '''import React from "react";
import { classNames } from "../../utils/helpers";

interface SkeletonProps {
  className?: string;
  lines?: number;
  circle?: boolean;
}

export default function Skeleton({ className, lines = 1, circle = false }: SkeletonProps) {
  if (circle) return <div className={classNames("rounded-full bg-white/5 animate-pulse", className)} />;
  return (
    <div className="flex flex-col gap-2">
      {Array.from({ length: lines }).map((_, i) => (
        <div key={i} className={classNames("rounded-lg bg-white/5 animate-pulse h-4", i === lines - 1 && lines > 1 ? "w-3/4" : "w-full", className)} />
      ))}
    </div>
  );
}
''',

"frontend/src/components/ui/Divider.tsx": '''import React from "react";
import { classNames } from "../../utils/helpers";

interface DividerProps {
  label?: string;
  className?: string;
}

export default function Divider({ label, className }: DividerProps) {
  if (label) return (
    <div className={classNames("flex items-center gap-3", className)}>
      <div className="flex-1 h-px bg-white/10" />
      <span className="text-gray-500 text-xs">{label}</span>
      <div className="flex-1 h-px bg-white/10" />
    </div>
  );
  return <div className={classNames("h-px bg-white/10", className)} />;
}
''',

"frontend/src/components/ui/Progress.tsx": '''import React from "react";
import { classNames } from "../../utils/helpers";

interface ProgressProps {
  value: number;
  max?: number;
  label?: string;
  showValue?: boolean;
  color?: "violet" | "emerald" | "amber" | "red" | "blue";
  size?: "sm" | "md" | "lg";
}

const colors = {
  violet: "bg-gradient-to-r from-violet-600 to-violet-400",
  emerald: "bg-gradient-to-r from-emerald-600 to-emerald-400",
  amber: "bg-gradient-to-r from-amber-600 to-amber-400",
  red: "bg-gradient-to-r from-red-600 to-red-400",
  blue: "bg-gradient-to-r from-blue-600 to-blue-400",
};

const sizes = { sm: "h-1.5", md: "h-2.5", lg: "h-4" };

export default function Progress({ value, max = 100, label, showValue = false, color = "violet", size = "md" }: ProgressProps) {
  const pct = Math.min(100, (value / max) * 100);
  return (
    <div className="w-full">
      {(label || showValue) && (
        <div className="flex justify-between mb-1.5">
          {label && <span className="text-gray-400 text-sm">{label}</span>}
          {showValue && <span className="text-gray-400 text-sm">{Math.round(pct)}%</span>}
        </div>
      )}
      <div className={classNames("w-full bg-white/10 rounded-full overflow-hidden", sizes[size])}>
        <div className={classNames("h-full rounded-full transition-all duration-700", colors[color])} style={{ width: `${pct}%` }} />
      </div>
    </div>
  );
}
''',

"frontend/src/components/sections/ContactForm.tsx": '''import React, { useState } from "react";
import Button from "../ui/Button";
import Input from "../ui/Input";
import Textarea from "../ui/Textarea";
import Toast from "../ui/Toast";

interface ContactFormProps {
  endpoint?: string;
  onSuccess?: () => void;
}

export default function ContactForm({ endpoint = "/api/v1/contact", onSuccess }: ContactFormProps) {
  const [form, setForm] = useState({ name: "", email: "", subject: "", message: "" });
  const [loading, setLoading] = useState(false);
  const [toast, setToast] = useState<{ message: string; type: "success" | "error" } | null>(null);

  const submit = async (e: React.FormEvent) => {
    e.preventDefault(); setLoading(true);
    try {
      const r = await fetch(endpoint, { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify(form) });
      const d = await r.json();
      setToast({ message: d.message || (r.ok ? "Message sent successfully!" : "Error sending message."), type: r.ok ? "success" : "error" });
      if (r.ok) { setForm({ name: "", email: "", subject: "", message: "" }); onSuccess?.(); }
    } catch { setToast({ message: "Network error. Please try again.", type: "error" }); }
    finally { setLoading(false); }
  };

  return (
    <div>
      {toast && <Toast message={toast.message} type={toast.type} onClose={() => setToast(null)} />}
      <form onSubmit={submit} className="flex flex-col gap-5">
        <div className="grid grid-cols-1 sm:grid-cols-2 gap-5">
          <Input label="Full Name" value={form.name} onChange={e => setForm(f => ({ ...f, name: e.target.value }))} placeholder="Your name" required />
          <Input label="Email Address" type="email" value={form.email} onChange={e => setForm(f => ({ ...f, email: e.target.value }))} placeholder="your@email.com" required />
        </div>
        <Input label="Subject" value={form.subject} onChange={e => setForm(f => ({ ...f, subject: e.target.value }))} placeholder="How can we help?" />
        <Textarea label="Message" value={form.message} onChange={e => setForm(f => ({ ...f, message: e.target.value }))} placeholder="Tell us more..." required />
        <Button type="submit" loading={loading} size="lg">Send Message →</Button>
      </form>
    </div>
  );
}
''',

"frontend/src/components/sections/HeroSection.tsx": '''import React, { ReactNode } from "react";
import { classNames } from "../../utils/helpers";

interface HeroSectionProps {
  title: ReactNode;
  subtitle?: ReactNode;
  cta?: ReactNode;
  badge?: ReactNode;
  image?: string;
  className?: string;
  centered?: boolean;
  minHeight?: string;
}

export default function HeroSection({ title, subtitle, cta, badge, image, className, centered = true, minHeight = "min-h-[80vh]" }: HeroSectionProps) {
  return (
    <section className={classNames("relative flex items-center overflow-hidden px-6 py-20", minHeight, className)}>
      {image && (
        <div className="absolute inset-0 z-0">
          <img src={image} alt="" className="w-full h-full object-cover opacity-30" />
          <div className="absolute inset-0 bg-gradient-to-b from-black/70 via-black/50 to-black" />
        </div>
      )}
      <div className={classNames("relative z-10 w-full", centered ? "max-w-4xl mx-auto text-center" : "max-w-7xl mx-auto")}>
        {badge && <div className="mb-6 animate-fadeInUp">{badge}</div>}
        <div className="mb-6 animate-fadeInUp">{title}</div>
        {subtitle && <div className="mb-10 animate-fadeInUp">{subtitle}</div>}
        {cta && <div className="animate-fadeInUp">{cta}</div>}
      </div>
    </section>
  );
}
''',

"frontend/src/components/sections/FeatureGrid.tsx": '''import React from "react";
import Card from "../ui/Card";

interface Feature {
  icon: string;
  title: string;
  desc: string;
}

interface FeatureGridProps {
  features: Feature[];
  columns?: 2 | 3 | 4;
}

export default function FeatureGrid({ features, columns = 3 }: FeatureGridProps) {
  const gridCols = { 2: "md:grid-cols-2", 3: "lg:grid-cols-3", 4: "lg:grid-cols-4" }[columns];
  return (
    <div className={`grid grid-cols-1 ${gridCols} gap-5`}>
      {features.map((f, i) => (
        <Card key={f.title} hover className="animate-fadeInUp" padding="lg">
          <div className="text-3xl mb-4">{f.icon}</div>
          <h3 className="text-white font-semibold mb-2">{f.title}</h3>
          <p className="text-gray-500 text-sm leading-relaxed">{f.desc}</p>
        </Card>
      ))}
    </div>
  );
}
''',

"frontend/src/components/layout/MobileMenu.tsx": '''import React, { ReactNode, useEffect } from "react";

interface MobileMenuProps {
  isOpen: boolean;
  onClose: () => void;
  children: ReactNode;
}

export default function MobileMenu({ isOpen, onClose, children }: MobileMenuProps) {
  useEffect(() => {
    if (isOpen) document.body.style.overflow = "hidden";
    else document.body.style.overflow = "";
    return () => { document.body.style.overflow = ""; };
  }, [isOpen]);

  if (!isOpen) return null;

  return (
    <div className="fixed inset-0 z-50 md:hidden">
      <div className="absolute inset-0 bg-black/60 backdrop-blur-sm" onClick={onClose} />
      <div className="absolute right-0 top-0 bottom-0 w-72 bg-gray-950 border-l border-white/10 flex flex-col p-6 overflow-y-auto animate-slideInRight">
        <button onClick={onClose} className="self-end text-gray-400 hover:text-white mb-8 text-2xl leading-none">&times;</button>
        {children}
      </div>
    </div>
  );
}
''',

"frontend/src/components/layout/Breadcrumb.tsx": '''import React from "react";
import { Link } from "react-router-dom";

interface BreadcrumbItem {
  label: string;
  href?: string;
}

interface BreadcrumbProps {
  items: BreadcrumbItem[];
}

export default function Breadcrumb({ items }: BreadcrumbProps) {
  return (
    <nav className="flex items-center gap-2 text-sm text-gray-500" aria-label="Breadcrumb">
      {items.map((item, i) => (
        <React.Fragment key={item.label}>
          {i > 0 && <span>/</span>}
          {item.href ? (
            <Link to={item.href} className="hover:text-white transition-colors">{item.label}</Link>
          ) : (
            <span className="text-gray-300">{item.label}</span>
          )}
        </React.Fragment>
      ))}
    </nav>
  );
}
''',

"frontend/src/utils/analytics.ts": '''/**
 * Analytics utilities.
 * Replace with your actual analytics provider (Google Analytics, Mixpanel, etc.)
 */

export const analytics = {
  track: (event: string, properties?: Record<string, unknown>) => {
    if (typeof window !== "undefined" && process.env.NODE_ENV === "production") {
      console.log("[Analytics]", event, properties);
      // Example: window.gtag?.("event", event, properties);
    }
  },
  page: (name: string) => {
    if (typeof window !== "undefined" && process.env.NODE_ENV === "production") {
      console.log("[Analytics] Page view:", name);
    }
  },
  identify: (userId: string, traits?: Record<string, unknown>) => {
    if (typeof window !== "undefined" && process.env.NODE_ENV === "production") {
      console.log("[Analytics] Identify:", userId, traits);
    }
  },
};
''',

"frontend/src/utils/validators.ts": '''export function isValidEmail(email: string): boolean {
  return /^[^\\s@]+@[^\\s@]+[.][^\\s@]+$/.test(email);
}

export function isValidPhone(phone: string): boolean {
  const digits = phone.replace(/\D/g, "");
  return digits.length >= 7 && digits.length <= 15;
}

export function isValidUrl(url: string): boolean {
  try { new URL(url); return true; } catch { return false; }
}

export function validateForm(
  data: Record<string, string>,
  rules: Record<string, { required?: boolean; minLength?: number; maxLength?: number; pattern?: RegExp }>
): Record<string, string> {
  const errors: Record<string, string> = {};
  for (const [field, rule] of Object.entries(rules)) {
    const value = data[field] || "";
    if (rule.required && !value.trim()) errors[field] = "This field is required.";
    else if (rule.minLength && value.length < rule.minLength) errors[field] = `Minimum ${rule.minLength} characters.`;
    else if (rule.maxLength && value.length > rule.maxLength) errors[field] = `Maximum ${rule.maxLength} characters.`;
    else if (rule.pattern && !rule.pattern.test(value)) errors[field] = "Invalid format.";
  }
  return errors;
}
''',

"frontend/src/utils/format.ts": '''export function formatNumber(n: number, locale = "en-US"): string {
  return new Intl.NumberFormat(locale).format(n);
}

export function formatCompact(n: number): string {
  if (n >= 1_000_000) return `${(n / 1_000_000).toFixed(1)}M`;
  if (n >= 1_000) return `${(n / 1_000).toFixed(1)}K`;
  return String(n);
}

export function formatFileSize(bytes: number): string {
  const sizes = ["B", "KB", "MB", "GB"];
  if (bytes === 0) return "0 B";
  const i = Math.floor(Math.log(bytes) / Math.log(1024));
  return `${(bytes / Math.pow(1024, i)).toFixed(1)} ${sizes[i]}`;
}

export function capitalize(s: string): string {
  return s.charAt(0).toUpperCase() + s.slice(1).toLowerCase();
}

export function titleCase(s: string): string {
  return s.split(" ").map(capitalize).join(" ");
}
''',

"frontend/public/robots.txt": '''User-agent: *
Allow: /

Sitemap: https://example.com/sitemap.xml
''',

"frontend/public/site.webmanifest": '''{
  "name": "{{SITE_NAME}}",
  "short_name": "{{SITE_NAME}}",
  "icons": [
    { "src": "/favicon.svg", "sizes": "any", "type": "image/svg+xml" }
  ],
  "theme_color": "#6366f1",
  "background_color": "#0a0a1a",
  "display": "standalone",
  "start_url": "/"
}
''',

"docker-compose.yml": '''version: "3.8"
services:
  backend:
    build: ./backend
    ports:
      - "8000:8000"
    volumes:
      - ./backend:/app
    environment:
      - DEBUG=true
    command: python run.py

  frontend:
    build: ./frontend
    ports:
      - "5173:5173"
    volumes:
      - ./frontend:/app
      - /app/node_modules
    command: npm run dev
''',

"backend/Dockerfile": '''FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
EXPOSE 8000
CMD ["python", "run.py"]
''',

"frontend/Dockerfile": '''FROM node:20-alpine
WORKDIR /app
COPY package*.json ./
RUN npm ci
COPY . .
EXPOSE 5173
CMD ["npm", "run", "dev", "--", "--host"]
''',

"DEVELOPMENT.md": '''# Development Guide

## Prerequisites
- Python 3.11+
- Node.js 20+
- Docker (optional)

## Local Development

### Backend Setup
```bash
cd backend
python -m venv venv
source venv/bin/activate  # Windows: venv\\Scripts\\activate
pip install -r requirements.txt
python run.py
```
Backend runs at http://localhost:8000
API docs at http://localhost:8000/docs

### Frontend Setup
```bash
cd frontend
npm install
npm run dev
```
Frontend runs at http://localhost:5173

## Docker Setup
```bash
docker-compose up
```

## Project Structure
```
backend/
├── main.py          # FastAPI app entry
├── routers/         # API route handlers
├── models/          # Pydantic schemas
├── core/            # Config
├── utils/           # Utilities
└── middleware/      # Rate limiting, etc.

frontend/
└── src/
    ├── pages/       # Page components
    ├── components/  # Reusable components
    │   ├── ui/      # Base UI components
    │   ├── layout/  # Layout components
    │   └── sections/# Section components
    ├── hooks/       # Custom hooks
    ├── contexts/    # React contexts
    ├── services/    # API services
    ├── types/       # TypeScript types
    └── utils/       # Utilities
```

## Adding New Pages
1. Create `frontend/src/pages/NewPage.tsx`
2. Add route to `frontend/src/App.tsx`
3. Add nav link if needed

## Adding New API Endpoints
1. Add router function to `backend/routers/`
2. Register in `backend/main.py`
''',

    }


# ─────────────────────────────────────────────────────────────────────────────
# TEMPLATE 1: E-COMMERCE (Glassmorphism - violet + cyan)
# ─────────────────────────────────────────────────────────────────────────────

ECOMMERCE_TEMPLATE: Dict[str, str] = {
"frontend/src/App.tsx": '''import React, { useState, useCallback, useContext } from "react";
import { BrowserRouter, Routes, Route, Link, useLocation } from "react-router-dom";
import { AppProvider } from "./contexts/AppContext";
import ScrollToTop from "./components/layout/ScrollToTop";
import PageTransition from "./components/layout/PageTransition";
import Home from "./pages/Home";
import Products from "./pages/Products";
import ProductDetail from "./pages/ProductDetail";
import Cart from "./pages/Cart";
import About from "./pages/About";
import Contact from "./pages/Contact";
import { useScrollPosition } from "./hooks/useScrollPosition";
import { Item } from "./types";

export const CartContext = React.createContext<{
  cart: Array<Item & { qty: number }>;
  addToCart: (i: Item) => void;
  removeFromCart: (id: string) => void;
  updateQty: (id: string, qty: number) => void;
  totalItems: number;
  totalPrice: number;
} | null>(null);

function NavBar() {
  const [open, setOpen] = React.useState(false);
  const { isScrolled } = useScrollPosition();
  const loc = useLocation();
  const cart = useContext(CartContext);
  const total = cart?.totalItems ?? 0;
  const links = [{ href: "/", label: "Home" }, { href: "/products", label: "Shop" }, { href: "/about", label: "About" }, { href: "/contact", label: "Contact" }];
  return <nav className={`fixed top-0 left-0 right-0 z-50 transition-all duration-300 ${isScrolled ? "bg-black/80 backdrop-blur-xl border-b border-white/10" : "bg-transparent"}`}>
    <div className="max-w-7xl mx-auto px-6 py-4 flex items-center justify-between">
      <Link to="/" className="flex items-center gap-2 group">
        <div className="w-8 h-8 rounded-lg bg-gradient-to-br from-violet-500 to-cyan-500 flex items-center justify-center text-white font-bold text-sm group-hover:scale-110 transition-transform">{"{{SITE_NAME}}"[0]}</div>
        <span className="text-xl font-bold text-white">{"{{SITE_NAME}}"}</span>
      </Link>
      <div className="hidden md:flex items-center gap-8">
        {links.map(({ href, label }) => <Link key={href} to={href} className={`text-sm font-medium transition-colors relative group ${loc.pathname === href ? "text-violet-400" : "text-gray-300 hover:text-white"}`}>
          {label}<span className={`absolute -bottom-1 left-0 h-0.5 bg-gradient-to-r from-violet-500 to-cyan-500 transition-all duration-300 ${loc.pathname === href ? "w-full" : "w-0 group-hover:w-full"}`} />
        </Link>)}
        <Link to="/cart" className="relative flex items-center gap-2 px-5 py-2.5 rounded-xl bg-gradient-to-r from-violet-600 to-cyan-600 text-white text-sm font-semibold hover:opacity-90 shadow-lg">
          🛒 Cart {total > 0 && <span className="absolute -top-2 -right-2 w-5 h-5 rounded-full bg-white text-violet-600 text-xs flex items-center justify-center font-bold">{total}</span>}
        </Link>
      </div>
      <button className="md:hidden text-white p-2" onClick={() => setOpen(!open)}>
        <svg className="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d={open ? "M6 18L18 6M6 6l12 12" : "M4 6h16M4 12h16M4 18h16"} /></svg>
      </button>
    </div>
    {open && <div className="md:hidden bg-black/95 backdrop-blur-xl border-t border-white/10 px-6 py-4 flex flex-col gap-4">
      {links.map(({ href, label }) => <Link key={href} to={href} className="text-gray-300 hover:text-white font-medium" onClick={() => setOpen(false)}>{label}</Link>)}
      <Link to="/cart" className="text-violet-400 font-semibold" onClick={() => setOpen(false)}>Cart ({total})</Link>
    </div>}
  </nav>;
}

export default function App() {
  const [cart, setCart] = useState<Array<Item & { qty: number }>>([]);
  const addToCart = useCallback((item: Item) => setCart(p => { const ex = p.find(i => i.id === item.id); return ex ? p.map(i => i.id === item.id ? { ...i, qty: i.qty + 1 } : i) : [...p, { ...item, qty: 1 }]; }), []);
  const removeFromCart = useCallback((id: string) => setCart(p => p.filter(i => i.id !== id)), []);
  const updateQty = useCallback((id: string, qty: number) => setCart(p => qty <= 0 ? p.filter(i => i.id !== id) : p.map(i => i.id === id ? { ...i, qty } : i)), []);
  const totalItems = cart.reduce((s, i) => s + i.qty, 0);
  const totalPrice = cart.reduce((s, i) => s + i.price * i.qty, 0);
  return <AppProvider><CartContext.Provider value={{ cart, addToCart, removeFromCart, updateQty, totalItems, totalPrice }}>
    <BrowserRouter><div className="min-h-screen" style={{ background: "linear-gradient(135deg,#0a0a1a 0%,#0d0820 50%,#0a0a1a 100%)" }}>
      <NavBar /><ScrollToTop />
      <main className="pt-16"><PageTransition><Routes>
        <Route path="/" element={<Home />} /><Route path="/products" element={<Products />} />
        <Route path="/products/:id" element={<ProductDetail />} /><Route path="/cart" element={<Cart />} />
        <Route path="/about" element={<About />} /><Route path="/contact" element={<Contact />} />
      </Routes></PageTransition></main>
      <footer className="border-t border-white/5 py-12 px-6 mt-8">
        <div className="max-w-7xl mx-auto grid grid-cols-1 md:grid-cols-4 gap-8 mb-8">
          <div><p className="text-white font-bold text-xl mb-3">{"{{SITE_NAME}}"}</p><p className="text-gray-500 text-sm">{"{{TAGLINE}}"}</p></div>
          {[["Shop", ["All Products", "Featured", "New Arrivals", "Sale"]], ["Company", ["About", "Contact", "Privacy", "Terms"]]].map(([t, links]) => <div key={t as string}><p className="text-gray-400 font-semibold mb-3 text-sm uppercase tracking-wider">{t}</p><div className="flex flex-col gap-2">{(links as string[]).map(l => <Link key={l} to="/" className="text-gray-500 hover:text-gray-300 text-sm">{l}</Link>)}</div></div>)}
          <div><p className="text-gray-400 font-semibold mb-3 text-sm uppercase tracking-wider">Contact</p><div className="flex flex-col gap-2 text-gray-500 text-sm"><p>{"{{EMAIL}}"}</p><p>{"{{PHONE}}"}</p><p>{"{{ADDRESS}}"}</p></div></div>
        </div>
        <div className="border-t border-white/5 pt-6 flex flex-col md:flex-row justify-between gap-4">
          <p className="text-gray-600 text-sm">© 2024 {"{{SITE_NAME}}"}. All rights reserved.</p>
          <div className="flex gap-4">{["Twitter", "Instagram", "LinkedIn"].map(s => <a key={s} href="#" className="text-gray-600 hover:text-gray-400 text-sm">{s}</a>)}</div>
        </div>
      </footer>
    </div></BrowserRouter>
  </CartContext.Provider></AppProvider>;
}
''',
"frontend/src/pages/Home.tsx": '''import React, { useContext } from "react";
import { Link } from "react-router-dom";
import { CartContext } from "../App";
import SEO from "../components/layout/SEO";
import AnimatedCounter from "../components/sections/AnimatedCounter";
import TestimonialCard from "../components/sections/TestimonialCard";
import NewsletterSection from "../components/sections/NewsletterSection";
import Button from "../components/ui/Button";
import Badge from "../components/ui/Badge";
import { Testimonial } from "../types";

const TESTIMONIALS: Testimonial[] = [
  { id: 1, name: "Alex Chen", role: "Designer", company: "Studio X", avatar: "https://images.unsplash.com/photo-1535713875002-d1d0cf377fde?w=80&q=80", content: "Absolutely exceptional quality. Delivery was faster than expected.", rating: 5 },
  { id: 2, name: "Sarah Mitchell", role: "CEO", company: "Apex Co", avatar: "https://images.unsplash.com/photo-1494790108377-be9c29b29330?w=80&q=80", content: "Premium quality at a fair price. Nothing else compares.", rating: 5 },
  { id: 3, name: "James Park", role: "Developer", company: "Tech Labs", avatar: "https://images.unsplash.com/photo-1507003211169-0a1dd7228f2d?w=80&q=80", content: "Customer service went above and beyond to ensure satisfaction.", rating: 4.5 },
];

const FEATURES = [
  { icon: "✦", title: "Premium Quality", desc: "Every item crafted with finest materials and rigorous quality control." },
  { icon: "⚡", title: "Fast Delivery", desc: "Express shipping available. Most orders arrive within 2-3 business days." },
  { icon: "🔒", title: "Secure Checkout", desc: "256-bit SSL encryption protects every transaction." },
  { icon: "↩", title: "Easy Returns", desc: "30-day hassle-free returns. No questions asked." },
  { icon: "💬", title: "24/7 Support", desc: "Our expert team is always ready to help." },
  { icon: "🏆", title: "Award Winning", desc: "Recognized for excellence in design and experience." },
];

export default function Home() {
  const cart = useContext(CartContext);
  return <div>
    <SEO title="Home" description="{{TAGLINE}}" />
    <section className="relative min-h-screen flex items-center overflow-hidden">
      <div className="absolute inset-0 pointer-events-none">
        <div className="absolute top-20 left-1/4 w-96 h-96 bg-violet-600/20 rounded-full blur-3xl animate-pulse" />
        <div className="absolute bottom-20 right-1/4 w-80 h-80 bg-cyan-600/20 rounded-full blur-3xl animate-pulse" />
      </div>
      <div className="relative max-w-7xl mx-auto px-6 pt-20 pb-32 grid grid-cols-1 lg:grid-cols-2 gap-16 items-center">
        <div>
          <div className="inline-flex items-center gap-2 px-4 py-2 rounded-full bg-violet-500/10 border border-violet-500/20 text-violet-400 text-sm mb-8 animate-fadeInUp">
            <span className="w-2 h-2 bg-violet-400 rounded-full animate-pulse" /> Free shipping on orders over $100
          </div>
          <h1 className="text-5xl md:text-7xl font-bold text-white leading-tight mb-6 animate-fadeInUp">
            {"{{SITE_NAME}}"}<span className="block text-gradient">Redefined.</span>
          </h1>
          <p className="text-xl text-gray-400 leading-relaxed mb-10 animate-fadeInUp">{"{{TAGLINE}}"} Experience luxury that transcends expectations.</p>
          <div className="flex flex-wrap gap-4 animate-fadeInUp">
            <Link to="/products"><Button variant="primary" size="lg">Shop Now →</Button></Link>
            <Link to="/about"><Button variant="secondary" size="lg">Our Story</Button></Link>
          </div>
          <div className="mt-12 flex gap-8 animate-fadeInUp">
            {[{ end: 50000, suffix: "+", label: "Customers" }, { end: 500, suffix: "+", label: "Products" }, { end: 99, suffix: "%", label: "Satisfaction" }].map(({ end, suffix, label }) => <div key={label}>
              <p className="text-3xl font-bold text-white"><AnimatedCounter end={end} suffix={suffix} /></p>
              <p className="text-gray-500 text-sm">{label}</p>
            </div>)}
          </div>
        </div>
        <div className="relative animate-fadeIn">
          <div className="grid grid-cols-2 gap-4">
            {[
              { name: "Signature Collection", price: 249, tag: "BESTSELLER", img: "https://images.unsplash.com/photo-1523275335684-37898b6baf30?w=500&q=80", full: true },
              { name: "Premium Series", price: 189, tag: "NEW", img: "https://images.unsplash.com/photo-1526170375885-4d8ecf77b99f?w=500&q=80" },
              { name: "Elite Edition", price: 329, tag: "LIMITED", img: "https://images.unsplash.com/photo-1491553895911-0055eca6402d?w=500&q=80" }
            ].map((p, i) => (
              <Link key={i} to="/products" className={`group relative rounded-2xl overflow-hidden hover-lift ${p.full ? "col-span-2" : ""}`} style={{ height: p.full ? "300px" : "200px" }}>
                <img src={p.img} alt={p.name} className="w-full h-full object-cover transition-transform duration-500 group-hover:scale-110" />
                <div className="absolute inset-0 bg-gradient-to-t from-black/80 to-transparent" />
                <div className="absolute bottom-4 left-4">
                  <Badge variant="primary">{p.tag}</Badge>
                  <p className="text-white font-semibold mt-2">{p.name}</p>
                  <p className="text-violet-400 font-bold">${p.price}</p>
                </div>
              </Link>
            ))}
          </div>
        </div>
      </div>
    </section>
    <section className="py-20 px-6 border-t border-white/5">
      <div className="max-w-7xl mx-auto">
        <h2 className="text-4xl font-bold text-white text-center mb-4">Why Choose <span className="text-gradient">{"{{SITE_NAME}}"}</span></h2>
        <p className="text-gray-400 text-center mb-16 max-w-xl mx-auto">Built on delivering exceptional quality and unmatched service.</p>
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
          {FEATURES.map((f, i) => <div key={f.title} className="p-6 rounded-2xl bg-white/3 border border-white/5 hover:border-violet-500/30 hover:bg-violet-500/5 transition-all group animate-fadeInUp" style={{ animationDelay: `${i * 0.1}s` }}>
            <div className="w-12 h-12 rounded-xl bg-gradient-to-br from-violet-500/20 to-cyan-500/20 flex items-center justify-center text-2xl mb-4 group-hover:scale-110 transition-transform">{f.icon}</div>
            <h3 className="text-white font-semibold mb-2">{f.title}</h3>
            <p className="text-gray-500 text-sm leading-relaxed">{f.desc}</p>
          </div>)}
        </div>
      </div>
    </section>
    <section className="py-20 px-6">
      <div className="max-w-7xl mx-auto">
        <h2 className="text-4xl font-bold text-white text-center mb-12">What Our <span className="text-gradient">Customers Say</span></h2>
        <div className="grid grid-cols-1 md:grid-cols-3 gap-6">{TESTIMONIALS.map(t => <TestimonialCard key={t.id} testimonial={t} />)}</div>
      </div>
    </section>
    <div className="border-t border-white/5"><NewsletterSection /></div>
  </div>;
}
''',
"frontend/src/pages/Products.tsx": '''import React, { useState, useEffect, useContext } from "react";
import { Link } from "react-router-dom";
import { CartContext } from "../App";
import { Item } from "../types";
import SEO from "../components/layout/SEO";
import Button from "../components/ui/Button";
import Badge from "../components/ui/Badge";
import LoadingSpinner from "../components/ui/LoadingSpinner";
import StarRating from "../components/ui/StarRating";
import Toast from "../components/ui/Toast";
import { formatPrice } from "../utils/helpers";

const PRODUCTS: Item[] = [
  { id: "1", name: "Signature Alpha", price: 249, description: "Premium craftsmanship, timeless design.", image: "https://images.unsplash.com/photo-1523275335684-37898b6baf30?w=500&q=80", category: "featured", rating: 4.9, reviews: 128, badge: "BESTSELLER" },
  { id: "2", name: "Elite Pro Series", price: 329, description: "Professional grade excellence.", image: "https://images.unsplash.com/photo-1526170375885-4d8ecf77b99f?w=500&q=80", category: "new", rating: 4.8, reviews: 96, badge: "NEW" },
  { id: "3", name: "Urban Classic", price: 189, description: "Designed for everyday luxury.", image: "https://images.unsplash.com/photo-1542291026-7eec264c27ff?w=500&q=80", category: "classic", rating: 4.7, reviews: 215 },
  { id: "4", name: "Limited Edition X", price: 499, description: "Exclusive limited release.", image: "https://images.unsplash.com/photo-1491553895911-0055eca6402d?w=500&q=80", category: "limited", rating: 5.0, reviews: 34, badge: "LIMITED" },
  { id: "5", name: "Minimal Collection", price: 149, description: "Less is more perfected.", image: "https://images.unsplash.com/photo-1585386959984-a4155224a1ad?w=500&q=80", category: "classic", rating: 4.6, reviews: 183 },
  { id: "6", name: "Premium Bundle", price: 599, description: "Complete luxury package.", image: "https://images.unsplash.com/photo-1548036328-c9fa89d128fa?w=500&q=80", category: "bundle", rating: 4.9, reviews: 47, badge: "EXCLUSIVE" },
];

const CATEGORIES = ["All", "featured", "new", "classic", "limited", "bundle"];

export default function Products() {
  const [category, setCategory] = useState("All");
  const [sort, setSort] = useState("default");
  const [toast, setToast] = useState<string | null>(null);
  const cart = useContext(CartContext);

  const filtered = PRODUCTS.filter(p => category === "All" || p.category === category)
    .sort((a, b) => sort === "price-asc" ? a.price - b.price : sort === "price-desc" ? b.price - a.price : sort === "rating" ? (b.rating || 0) - (a.rating || 0) : 0);

  const handleAdd = (p: Item) => {
    cart?.addToCart(p);
    setToast(`${p.name} added to cart!`);
  };

  return <div className="min-h-screen py-12 px-6">
    <SEO title="Shop" />
    {toast && <Toast message={toast} type="success" onClose={() => setToast(null)} />}
    <div className="max-w-7xl mx-auto">
      <div className="text-center mb-12">
        <h1 className="text-5xl font-bold text-white mb-4">Our <span className="text-gradient">Collection</span></h1>
        <p className="text-gray-400 max-w-xl mx-auto">Curated products crafted for those who demand excellence.</p>
      </div>
      <div className="flex flex-wrap items-center justify-between gap-4 mb-8">
        <div className="flex flex-wrap gap-2">
          {CATEGORIES.map(c => <button key={c} onClick={() => setCategory(c)} className={`px-4 py-2 rounded-xl text-sm font-medium transition-all capitalize ${category === c ? "bg-violet-600 text-white" : "bg-white/5 text-gray-400 hover:bg-white/10 hover:text-white border border-white/10"}`}>{c}</button>)}
        </div>
        <select value={sort} onChange={e => setSort(e.target.value)} className="px-4 py-2 rounded-xl bg-white/5 border border-white/10 text-gray-300 text-sm focus:outline-none focus:border-violet-500">
          <option value="default">Sort: Default</option>
          <option value="price-asc">Price: Low to High</option>
          <option value="price-desc">Price: High to Low</option>
          <option value="rating">Highest Rated</option>
        </select>
      </div>
      <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-6">
        {filtered.map((p, i) => <div key={p.id} className="group rounded-2xl overflow-hidden bg-white/3 border border-white/5 hover:border-violet-500/30 transition-all hover-lift animate-fadeInUp" style={{ animationDelay: `${i * 0.08}s` }}>
          <div className="relative overflow-hidden h-56">
            <Link to={`/products/${p.id}`}>
              <img src={p.image} alt={p.name} className="w-full h-full object-cover transition-transform duration-500 group-hover:scale-110" />
            </Link>
            {p.badge && <div className="absolute top-3 left-3"><Badge variant="primary">{p.badge}</Badge></div>}
            <button onClick={() => handleAdd(p)} className="absolute bottom-3 right-3 px-4 py-2 bg-violet-600 text-white text-xs font-semibold rounded-xl opacity-0 group-hover:opacity-100 transition-all hover:bg-violet-700 shadow-lg">
              + Add to Cart
            </button>
          </div>
          <div className="p-5">
            <div className="flex items-start justify-between gap-2 mb-2">
              <Link to={`/products/${p.id}`} className="text-white font-semibold hover:text-violet-400 transition-colors">{p.name}</Link>
              <span className="text-violet-400 font-bold whitespace-nowrap">{formatPrice(p.price)}</span>
            </div>
            <p className="text-gray-500 text-sm mb-3">{p.description}</p>
            {p.rating && <div className="flex items-center gap-2"><StarRating rating={p.rating} size="sm" /><span className="text-gray-500 text-xs">({p.reviews})</span></div>}
          </div>
        </div>)}
      </div>
    </div>
  </div>;
}
''',
"frontend/src/pages/ProductDetail.tsx": '''import React, { useContext, useState } from "react";
import { useParams, Link } from "react-router-dom";
import { CartContext } from "../App";
import SEO from "../components/layout/SEO";
import Button from "../components/ui/Button";
import Badge from "../components/ui/Badge";
import StarRating from "../components/ui/StarRating";
import Toast from "../components/ui/Toast";
import { formatPrice } from "../utils/helpers";

const PRODUCTS = [
  { id: "1", name: "Signature Alpha", price: 249, description: "Crafted from finest materials with meticulous attention to detail. Our Signature Alpha represents the pinnacle of our collection.", image: "https://images.unsplash.com/photo-1523275335684-37898b6baf30?w=800&q=80", category: "featured", rating: 4.9, reviews: 128, badge: "BESTSELLER", images: ["https://images.unsplash.com/photo-1523275335684-37898b6baf30?w=600&q=80", "https://images.unsplash.com/photo-1526170375885-4d8ecf77b99f?w=600&q=80", "https://images.unsplash.com/photo-1542291026-7eec264c27ff?w=600&q=80"] },
  { id: "2", name: "Elite Pro Series", price: 329, description: "Professional grade quality for those who accept nothing less than the best.", image: "https://images.unsplash.com/photo-1526170375885-4d8ecf77b99f?w=800&q=80", category: "new", rating: 4.8, reviews: 96, badge: "NEW", images: ["https://images.unsplash.com/photo-1526170375885-4d8ecf77b99f?w=600&q=80"] },
];

export default function ProductDetail() {
  const { id } = useParams();
  const cart = useContext(CartContext);
  const [activeImg, setActiveImg] = useState(0);
  const [qty, setQty] = useState(1);
  const [toast, setToast] = useState<string | null>(null);
  const product = PRODUCTS.find(p => p.id === id) || PRODUCTS[0];
  const imgs = product.images || [product.image];

  const handleAdd = () => {
    for (let i = 0; i < qty; i++) cart?.addToCart({ id: product.id, name: product.name, price: product.price, description: product.description, image: product.image });
    setToast(`${qty}x ${product.name} added to cart!`);
  };

  return <div className="min-h-screen py-12 px-6">
    <SEO title={product.name} />
    {toast && <Toast message={toast} type="success" onClose={() => setToast(null)} />}
    <div className="max-w-7xl mx-auto">
      <div className="flex items-center gap-2 text-sm text-gray-500 mb-8">
        <Link to="/" className="hover:text-white">Home</Link> <span>/</span>
        <Link to="/products" className="hover:text-white">Shop</Link> <span>/</span>
        <span className="text-white">{product.name}</span>
      </div>
      <div className="grid grid-cols-1 lg:grid-cols-2 gap-12">
        <div>
          <div className="rounded-2xl overflow-hidden h-96 mb-4">
            <img src={imgs[activeImg]} alt={product.name} className="w-full h-full object-cover" />
          </div>
          {imgs.length > 1 && <div className="flex gap-3">
            {imgs.map((img, i) => <button key={i} onClick={() => setActiveImg(i)} className={`w-20 h-20 rounded-xl overflow-hidden border-2 transition-all ${activeImg === i ? "border-violet-500" : "border-white/10 hover:border-white/30"}`}>
              <img src={img} alt="" className="w-full h-full object-cover" />
            </button>)}
          </div>}
        </div>
        <div className="flex flex-col gap-6">
          {product.badge && <Badge variant="primary">{product.badge}</Badge>}
          <h1 className="text-4xl font-bold text-white">{product.name}</h1>
          <div className="flex items-center gap-3">
            {product.rating && <StarRating rating={product.rating} />}
            <span className="text-gray-500 text-sm">({product.reviews} reviews)</span>
          </div>
          <p className="text-4xl font-bold text-violet-400">{formatPrice(product.price)}</p>
          <p className="text-gray-400 leading-relaxed">{product.description}</p>
          <div className="flex items-center gap-4">
            <div className="flex items-center gap-3 bg-white/5 rounded-xl px-4 py-2 border border-white/10">
              <button onClick={() => setQty(q => Math.max(1, q - 1))} className="text-white w-6 h-6 flex items-center justify-center hover:text-violet-400">−</button>
              <span className="text-white font-semibold w-8 text-center">{qty}</span>
              <button onClick={() => setQty(q => q + 1)} className="text-white w-6 h-6 flex items-center justify-center hover:text-violet-400">+</button>
            </div>
            <Button onClick={handleAdd} size="lg" className="flex-1">Add to Cart 🛒</Button>
          </div>
          <div className="grid grid-cols-3 gap-4 pt-6 border-t border-white/10">
            {[["🚚", "Free Shipping", "On orders $100+"], ["↩", "30-Day Returns", "No questions"], ["🔒", "Secure Payment", "256-bit SSL"]].map(([icon, title, desc]) => <div key={title as string} className="text-center p-3 rounded-xl bg-white/3">
              <div className="text-2xl mb-1">{icon}</div>
              <p className="text-white text-xs font-semibold">{title}</p>
              <p className="text-gray-600 text-xs">{desc}</p>
            </div>)}
          </div>
        </div>
      </div>
    </div>
  </div>;
}
''',
"frontend/src/pages/Cart.tsx": '''import React, { useContext } from "react";
import { Link } from "react-router-dom";
import { CartContext } from "../App";
import SEO from "../components/layout/SEO";
import Button from "../components/ui/Button";
import { formatPrice } from "../utils/helpers";

export default function Cart() {
  const cart = useContext(CartContext);
  const items = cart?.cart || [];

  if (!items.length) return <div className="min-h-screen flex items-center justify-center">
    <SEO title="Cart" />
    <div className="text-center">
      <div className="text-8xl mb-6">🛒</div>
      <h2 className="text-3xl font-bold text-white mb-4">Your cart is empty</h2>
      <p className="text-gray-400 mb-8">Looks like you haven't added anything yet.</p>
      <Link to="/products"><Button size="lg">Start Shopping →</Button></Link>
    </div>
  </div>;

  return <div className="min-h-screen py-12 px-6">
    <SEO title="Cart" />
    <div className="max-w-5xl mx-auto">
      <h1 className="text-4xl font-bold text-white mb-8">Shopping Cart <span className="text-violet-400">({cart?.totalItems})</span></h1>
      <div className="grid grid-cols-1 lg:grid-cols-3 gap-8">
        <div className="lg:col-span-2 flex flex-col gap-4">
          {items.map(item => <div key={item.id} className="flex items-center gap-4 p-5 rounded-2xl bg-white/3 border border-white/5">
            <img src={item.image} alt={item.name} className="w-20 h-20 rounded-xl object-cover" />
            <div className="flex-1">
              <h3 className="text-white font-semibold">{item.name}</h3>
              <p className="text-violet-400 font-bold">{formatPrice(item.price)}</p>
            </div>
            <div className="flex items-center gap-3 bg-white/5 rounded-xl px-3 py-1.5 border border-white/10">
              <button onClick={() => cart?.updateQty(item.id, item.qty - 1)} className="text-white hover:text-violet-400 w-5 h-5 flex items-center justify-center">−</button>
              <span className="text-white text-sm font-semibold w-6 text-center">{item.qty}</span>
              <button onClick={() => cart?.updateQty(item.id, item.qty + 1)} className="text-white hover:text-violet-400 w-5 h-5 flex items-center justify-center">+</button>
            </div>
            <div className="text-right">
              <p className="text-white font-bold">{formatPrice(item.price * item.qty)}</p>
              <button onClick={() => cart?.removeFromCart(item.id)} className="text-red-400 text-xs hover:text-red-300 mt-1">Remove</button>
            </div>
          </div>)}
        </div>
        <div className="p-6 rounded-2xl bg-white/3 border border-white/5 h-fit">
          <h3 className="text-white font-bold text-xl mb-6">Order Summary</h3>
          <div className="flex flex-col gap-3 mb-6">
            <div className="flex justify-between text-gray-400 text-sm"><span>Subtotal ({cart?.totalItems} items)</span><span className="text-white">{formatPrice(cart?.totalPrice || 0)}</span></div>
            <div className="flex justify-between text-gray-400 text-sm"><span>Shipping</span><span className="text-emerald-400">{(cart?.totalPrice || 0) >= 100 ? "FREE" : formatPrice(9.99)}</span></div>
            <div className="flex justify-between text-gray-400 text-sm"><span>Tax (8%)</span><span className="text-white">{formatPrice((cart?.totalPrice || 0) * 0.08)}</span></div>
            <div className="border-t border-white/10 pt-3 flex justify-between text-white font-bold text-lg"><span>Total</span><span className="text-violet-400">{formatPrice((cart?.totalPrice || 0) * 1.08 + ((cart?.totalPrice || 0) < 100 ? 9.99 : 0))}</span></div>
          </div>
          <Button size="lg" className="w-full">Proceed to Checkout</Button>
          <Link to="/products" className="block text-center text-gray-500 text-sm mt-4 hover:text-gray-300">← Continue Shopping</Link>
        </div>
      </div>
    </div>
  </div>;
}
''',
"frontend/src/pages/About.tsx": '''import React from "react";
import SEO from "../components/layout/SEO";
import AnimatedCounter from "../components/sections/AnimatedCounter";

const TEAM = [
  { name: "Alexandra Chen", role: "Founder & CEO", avatar: "https://images.unsplash.com/photo-1494790108377-be9c29b29330?w=300&q=80", bio: "Visionary leader with 15+ years in luxury retail." },
  { name: "Marcus Williams", role: "Chief Design Officer", avatar: "https://images.unsplash.com/photo-1507003211169-0a1dd7228f2d?w=300&q=80", bio: "Award-winning designer shaping the future of aesthetics." },
  { name: "Sofia Reyes", role: "Head of Operations", avatar: "https://images.unsplash.com/photo-1438761681033-6461ffad8d80?w=300&q=80", bio: "Operations expert ensuring seamless customer experiences." },
];

export default function About() {
  return <div className="min-h-screen py-12 px-6">
    <SEO title="About Us" />
    <div className="max-w-7xl mx-auto">
      <div className="text-center mb-20">
        <div className="inline-flex items-center gap-2 px-4 py-2 rounded-full bg-violet-500/10 border border-violet-500/20 text-violet-400 text-sm mb-6">Our Story</div>
        <h1 className="text-5xl md:text-6xl font-bold text-white mb-6">Crafted with <span className="text-gradient">Passion</span></h1>
        <p className="text-gray-400 text-xl max-w-3xl mx-auto leading-relaxed">{"{{DESCRIPTION}}"}</p>
      </div>
      <div className="grid grid-cols-2 md:grid-cols-4 gap-6 mb-20">
        {[{ end: 15, suffix: "+", label: "Years Experience" }, { end: 50000, suffix: "+", label: "Happy Customers" }, { end: 500, suffix: "+", label: "Products" }, { end: 99, suffix: "%", label: "Satisfaction" }].map(({ end, suffix, label }) => (
          <div key={label} className="text-center p-6 rounded-2xl bg-white/3 border border-white/5">
            <p className="text-4xl font-bold text-gradient mb-1"><AnimatedCounter end={end} suffix={suffix} /></p>
            <p className="text-gray-500 text-sm">{label}</p>
          </div>
        ))}
      </div>
      <div className="mb-20">
        <h2 className="text-4xl font-bold text-white text-center mb-12">Meet the <span className="text-gradient">Team</span></h2>
        <div className="grid grid-cols-1 md:grid-cols-3 gap-8">
          {TEAM.map(member => <div key={member.name} className="text-center p-6 rounded-2xl bg-white/3 border border-white/5 hover-lift hover:border-violet-500/30 transition-all">
            <img src={member.avatar} alt={member.name} className="w-24 h-24 rounded-full object-cover mx-auto mb-4 ring-4 ring-violet-500/20" />
            <h3 className="text-white font-bold text-lg">{member.name}</h3>
            <p className="text-violet-400 text-sm mb-3">{member.role}</p>
            <p className="text-gray-500 text-sm">{member.bio}</p>
          </div>)}
        </div>
      </div>
    </div>
  </div>;
}
''',
"frontend/src/pages/Contact.tsx": '''import React, { useState } from "react";
import SEO from "../components/layout/SEO";
import Button from "../components/ui/Button";
import Input from "../components/ui/Input";
import Textarea from "../components/ui/Textarea";
import Toast from "../components/ui/Toast";

export default function Contact() {
  const [form, setForm] = useState({ name: "", email: "", subject: "", message: "" });
  const [loading, setLoading] = useState(false);
  const [toast, setToast] = useState<{ message: string; type: "success" | "error" } | null>(null);

  const submit = async (e: React.FormEvent) => {
    e.preventDefault();
    setLoading(true);
    try {
      const r = await fetch("/api/v1/contact", { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify(form) });
      const d = await r.json();
      setToast({ message: d.message || "Message sent!", type: r.ok ? "success" : "error" });
      if (r.ok) setForm({ name: "", email: "", subject: "", message: "" });
    } catch { setToast({ message: "Network error. Please try again.", type: "error" }); }
    finally { setLoading(false); }
  };

  const update = (field: string) => (e: React.ChangeEvent<HTMLInputElement | HTMLTextAreaElement>) => setForm(f => ({ ...f, [field]: e.target.value }));

  return <div className="min-h-screen py-12 px-6">
    <SEO title="Contact Us" />
    {toast && <Toast message={toast.message} type={toast.type} onClose={() => setToast(null)} />}
    <div className="max-w-6xl mx-auto">
      <div className="text-center mb-16">
        <h1 className="text-5xl font-bold text-white mb-4">Get in <span className="text-gradient">Touch</span></h1>
        <p className="text-gray-400 max-w-xl mx-auto">Have a question or want to collaborate? We'd love to hear from you.</p>
      </div>
      <div className="grid grid-cols-1 lg:grid-cols-3 gap-8">
        <div className="flex flex-col gap-4">
          {[["📧", "Email", "{{EMAIL}}"], ["📞", "Phone", "{{PHONE}}"], ["📍", "Address", "{{ADDRESS}}"]].map(([icon, label, value]) => (
            <div key={label as string} className="p-5 rounded-2xl bg-white/3 border border-white/5 hover:border-violet-500/30 transition-all">
              <div className="text-2xl mb-3">{icon}</div>
              <p className="text-gray-400 text-sm mb-1">{label}</p>
              <p className="text-white font-medium text-sm">{value}</p>
            </div>
          ))}
        </div>
        <div className="lg:col-span-2 p-8 rounded-2xl bg-white/3 border border-white/5">
          <h2 className="text-2xl font-bold text-white mb-6">Send a Message</h2>
          <form onSubmit={submit} className="flex flex-col gap-5">
            <div className="grid grid-cols-1 sm:grid-cols-2 gap-5">
              <Input label="Name" value={form.name} onChange={update("name")} placeholder="Your name" required />
              <Input label="Email" type="email" value={form.email} onChange={update("email")} placeholder="your@email.com" required />
            </div>
            <Input label="Subject" value={form.subject} onChange={update("subject")} placeholder="What's this about?" />
            <Textarea label="Message" value={form.message} onChange={update("message")} placeholder="Your message..." required />
            <Button type="submit" loading={loading} size="lg">Send Message →</Button>
          </form>
        </div>
      </div>
    </div>
  </div>;
}
''',
}



# ─────────────────────────────────────────────────────────────────────────────
# TEMPLATE 2: SAAS (Navy + purple, dashboard style)
# ─────────────────────────────────────────────────────────────────────────────

SAAS_TEMPLATE: Dict[str, str] = {
"frontend/src/index.css": '''@tailwind base;
@tailwind components;
@tailwind utilities;

@layer base {
  * { box-sizing: border-box; margin: 0; padding: 0; }
  html { scroll-behavior: smooth; }
  body { font-family: "Inter", system-ui, sans-serif; -webkit-font-smoothing: antialiased; background: #050a1a; color: #e2e8f0; }
  ::-webkit-scrollbar { width: 6px; }
  ::-webkit-scrollbar-track { background: #050a1a; }
  ::-webkit-scrollbar-thumb { background: #334155; border-radius: 3px; }
}

@layer components {
  .text-gradient { background: linear-gradient(135deg, #818cf8, #c084fc); -webkit-background-clip: text; -webkit-text-fill-color: transparent; background-clip: text; }
  .glass { background: rgba(15, 23, 42, 0.8); backdrop-filter: blur(12px); border: 1px solid rgba(99, 102, 241, 0.15); }
  .card { background: rgba(15, 23, 42, 0.6); border: 1px solid rgba(99, 102, 241, 0.1); border-radius: 1rem; }
  .hover-lift { transition: transform 0.3s ease, box-shadow 0.3s ease; }
  .hover-lift:hover { transform: translateY(-4px); box-shadow: 0 20px 40px rgba(99,102,241,0.15); }
  .glow { box-shadow: 0 0 30px rgba(99,102,241,0.3); }
}
''',
"frontend/src/App.tsx": '''import React from "react";
import { BrowserRouter, Routes, Route, Link, useLocation } from "react-router-dom";
import { AppProvider } from "./contexts/AppContext";
import ScrollToTop from "./components/layout/ScrollToTop";
import PageTransition from "./components/layout/PageTransition";
import Home from "./pages/Home";
import Features from "./pages/Features";
import Pricing from "./pages/Pricing";
import Blog from "./pages/Blog";
import About from "./pages/About";
import Contact from "./pages/Contact";
import { useScrollPosition } from "./hooks/useScrollPosition";

function NavBar() {
  const [open, setOpen] = React.useState(false);
  const { isScrolled } = useScrollPosition();
  const loc = useLocation();
  const links = [{ href: "/", label: "Home" }, { href: "/features", label: "Features" }, { href: "/pricing", label: "Pricing" }, { href: "/blog", label: "Blog" }, { href: "/about", label: "About" }];
  return <nav className={`fixed top-0 left-0 right-0 z-50 transition-all duration-300 ${isScrolled ? "glass shadow-lg shadow-indigo-500/5" : "bg-transparent"}`}>
    <div className="max-w-7xl mx-auto px-6 py-4 flex items-center justify-between">
      <Link to="/" className="flex items-center gap-3">
        <div className="w-9 h-9 rounded-xl bg-gradient-to-br from-indigo-500 to-purple-600 flex items-center justify-center text-white font-bold text-sm shadow-lg shadow-indigo-500/30">{"{{SITE_NAME}}"[0]}</div>
        <span className="text-white font-bold text-lg">{"{{SITE_NAME}}"}</span>
      </Link>
      <div className="hidden md:flex items-center gap-6">
        {links.map(({ href, label }) => <Link key={href} to={href} className={`text-sm font-medium transition-colors ${loc.pathname === href ? "text-indigo-400" : "text-slate-400 hover:text-white"}`}>{label}</Link>)}
        <Link to="/contact" className="px-5 py-2.5 rounded-xl bg-gradient-to-r from-indigo-600 to-purple-600 text-white text-sm font-semibold hover:opacity-90 shadow-lg shadow-indigo-500/25 transition-all">Get Started Free</Link>
      </div>
      <button className="md:hidden text-slate-400 p-2" onClick={() => setOpen(!open)}>
        <svg className="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d={open ? "M6 18L18 6M6 6l12 12" : "M4 6h16M4 12h16M4 18h16"} /></svg>
      </button>
    </div>
    {open && <div className="md:hidden glass border-t border-indigo-500/10 px-6 py-4 flex flex-col gap-3">
      {links.map(({ href, label }) => <Link key={href} to={href} className="text-slate-300 hover:text-white font-medium py-2" onClick={() => setOpen(false)}>{label}</Link>)}
      <Link to="/contact" className="text-indigo-400 font-semibold py-2" onClick={() => setOpen(false)}>Get Started Free →</Link>
    </div>}
  </nav>;
}

export default function App() {
  return <AppProvider>
    <BrowserRouter>
      <div className="min-h-screen bg-[#050a1a]">
        <NavBar /><ScrollToTop />
        <main className="pt-16"><PageTransition><Routes>
          <Route path="/" element={<Home />} />
          <Route path="/features" element={<Features />} />
          <Route path="/pricing" element={<Pricing />} />
          <Route path="/blog" element={<Blog />} />
          <Route path="/about" element={<About />} />
          <Route path="/contact" element={<Contact />} />
        </Routes></PageTransition></main>
        <footer className="border-t border-indigo-500/10 py-12 px-6 mt-8">
          <div className="max-w-7xl mx-auto grid grid-cols-1 md:grid-cols-4 gap-8 mb-8">
            <div className="md:col-span-2">
              <div className="flex items-center gap-2 mb-4">
                <div className="w-8 h-8 rounded-lg bg-gradient-to-br from-indigo-500 to-purple-600 flex items-center justify-center text-white font-bold text-sm">{"{{SITE_NAME}}"[0]}</div>
                <span className="text-white font-bold">{"{{SITE_NAME}}"}</span>
              </div>
              <p className="text-slate-500 text-sm max-w-xs">{"{{TAGLINE}}"}</p>
            </div>
            {[["Product", ["Features", "Pricing", "Changelog", "Roadmap"]], ["Company", ["About", "Blog", "Contact", "Careers"]]].map(([title, items]) => (
              <div key={title as string}><p className="text-slate-300 font-semibold text-sm mb-3">{title}</p><div className="flex flex-col gap-2">{(items as string[]).map(i => <Link key={i} to="/" className="text-slate-500 hover:text-slate-300 text-sm">{i}</Link>)}</div></div>
            ))}
          </div>
          <div className="border-t border-indigo-500/10 pt-6 flex justify-between">
            <p className="text-slate-600 text-sm">© 2024 {"{{SITE_NAME}}"}. All rights reserved.</p>
          </div>
        </footer>
      </div>
    </BrowserRouter>
  </AppProvider>;
}
''',
"frontend/src/pages/Home.tsx": '''import React from "react";
import { Link } from "react-router-dom";
import SEO from "../components/layout/SEO";
import AnimatedCounter from "../components/sections/AnimatedCounter";
import TestimonialCard from "../components/sections/TestimonialCard";
import NewsletterSection from "../components/sections/NewsletterSection";
import Button from "../components/ui/Button";
import Badge from "../components/ui/Badge";
import { Testimonial } from "../types";

const TESTIMONIALS: Testimonial[] = [
  { id: 1, name: "Emma Rodriguez", role: "CTO", company: "TechFlow", avatar: "https://images.unsplash.com/photo-1494790108377-be9c29b29330?w=80&q=80", content: "Scaled from 10 to 10,000 users without a single outage. Incredible platform.", rating: 5 },
  { id: 2, name: "David Park", role: "Founder", company: "StartupXYZ", avatar: "https://images.unsplash.com/photo-1507003211169-0a1dd7228f2d?w=80&q=80", content: "Cut our development time by 60%. Best investment we made this year.", rating: 5 },
  { id: 3, name: "Sarah Johnson", role: "Head of Product", company: "ScaleUp", avatar: "https://images.unsplash.com/photo-1438761681033-6461ffad8d80?w=80&q=80", content: "The analytics dashboard alone is worth the price. Outstanding product.", rating: 4.5 },
];

const FEATURES = [
  { icon: "⚡", title: "Lightning Fast", desc: "99.9% uptime SLA with sub-100ms response times globally." },
  { icon: "🔒", title: "Enterprise Security", desc: "SOC 2 Type II certified. Bank-grade encryption at rest and in transit." },
  { icon: "📊", title: "Advanced Analytics", desc: "Real-time dashboards with custom reports and data exports." },
  { icon: "🔗", title: "300+ Integrations", desc: "Connect to your existing tools in minutes, not months." },
  { icon: "🤖", title: "AI Powered", desc: "Machine learning insights that predict trends before they happen." },
  { icon: "🌐", title: "Global Scale", desc: "Distributed across 20+ data centers worldwide." },
];

export default function Home() {
  return <div>
    <SEO title="Home" description="{{TAGLINE}}" />
    <section className="relative min-h-screen flex items-center overflow-hidden">
      <div className="absolute inset-0">
        <div className="absolute top-1/4 left-1/4 w-[600px] h-[600px] bg-indigo-600/10 rounded-full blur-3xl" />
        <div className="absolute bottom-1/4 right-1/4 w-[400px] h-[400px] bg-purple-600/10 rounded-full blur-3xl" />
        <div className="absolute inset-0" style={{ backgroundImage: "radial-gradient(rgba(99,102,241,0.07) 1px, transparent 1px)", backgroundSize: "30px 30px" }} />
      </div>
      <div className="relative max-w-7xl mx-auto px-6 pt-20 pb-24 text-center">
        <Badge variant="primary" className="mb-6 animate-fadeInUp">🚀 Now with AI-powered analytics</Badge>
        <h1 className="text-5xl md:text-7xl font-bold text-white leading-tight mb-6 animate-fadeInUp">
          The Platform That<br /><span className="text-gradient">Scales With You</span>
        </h1>
        <p className="text-xl text-slate-400 max-w-2xl mx-auto mb-10 leading-relaxed animate-fadeInUp">{"{{TAGLINE}}"} Build, deploy, and scale your applications with confidence using {"{{SITE_NAME}}"}.</p>
        <div className="flex flex-wrap gap-4 justify-center animate-fadeInUp">
          <Link to="/pricing"><Button variant="primary" size="lg">Start Free Trial →</Button></Link>
          <Link to="/features"><Button variant="secondary" size="lg">See Features</Button></Link>
        </div>
        <p className="text-slate-600 text-sm mt-4 animate-fadeInUp">No credit card required. 14-day free trial.</p>
        <div className="mt-20 glass rounded-2xl p-1 max-w-4xl mx-auto shadow-2xl shadow-indigo-500/10 animate-fadeIn">
          <div className="bg-[#0d1630] rounded-xl p-6">
            <div className="flex items-center gap-2 mb-4"><div className="w-3 h-3 rounded-full bg-red-500" /><div className="w-3 h-3 rounded-full bg-yellow-500" /><div className="w-3 h-3 rounded-full bg-green-500" /><span className="text-slate-500 text-xs ml-2">dashboard.{"{{SITE_NAME}}".toLowerCase()}.app</span></div>
            <div className="grid grid-cols-3 gap-3 mb-4">
              {[{ label: "Monthly Revenue", val: "$124K", up: true }, { label: "Active Users", val: "48.2K", up: true }, { label: "Uptime", val: "99.99%", up: false }].map(m => (
                <div key={m.label} className="bg-indigo-500/5 border border-indigo-500/10 rounded-xl p-3">
                  <p className="text-slate-500 text-xs">{m.label}</p>
                  <p className="text-white font-bold text-lg">{m.val}</p>
                  {m.up && <p className="text-emerald-400 text-xs">↑ 12% vs last month</p>}
                </div>
              ))}
            </div>
            <div className="h-20 bg-indigo-500/5 border border-indigo-500/10 rounded-xl flex items-end px-4 gap-1 pb-2">
              {[40, 65, 45, 80, 55, 90, 70, 95, 60, 100, 75, 85].map((h, i) => (
                <div key={i} style={{ height: `${h}%` }} className="flex-1 bg-gradient-to-t from-indigo-600 to-purple-500 rounded-t-sm opacity-70" />
              ))}
            </div>
          </div>
        </div>
      </div>
    </section>
    <section className="py-16 px-6 border-y border-indigo-500/10">
      <div className="max-w-7xl mx-auto">
        <p className="text-slate-500 text-center text-sm mb-8">Trusted by 10,000+ companies worldwide</p>
        <div className="grid grid-cols-2 md:grid-cols-4 gap-6 text-center">
          {[{ end: 10000, suffix: "+", label: "Companies" }, { end: 99.9, suffix: "%", label: "Uptime", decimals: 1 }, { end: 300, suffix: "+", label: "Integrations" }, { end: 24, suffix: "/7", label: "Support" }].map(({ end, suffix, label, decimals }) => (
            <div key={label}><p className="text-3xl font-bold text-white mb-1"><AnimatedCounter end={end} suffix={suffix} decimals={decimals} /></p><p className="text-slate-500 text-sm">{label}</p></div>
          ))}
        </div>
      </div>
    </section>
    <section className="py-20 px-6">
      <div className="max-w-7xl mx-auto">
        <div className="text-center mb-16">
          <Badge variant="info" className="mb-4">Features</Badge>
          <h2 className="text-4xl font-bold text-white mb-4">Everything You <span className="text-gradient">Need to Scale</span></h2>
          <p className="text-slate-400 max-w-xl mx-auto">Built for modern teams who need performance, security, and flexibility.</p>
        </div>
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-5">
          {FEATURES.map((f, i) => <div key={f.title} className="card p-6 hover-lift hover:border-indigo-500/30 transition-all animate-fadeInUp" style={{ animationDelay: `${i * 0.1}s` }}>
            <div className="w-12 h-12 rounded-xl bg-indigo-500/10 flex items-center justify-center text-2xl mb-4">{f.icon}</div>
            <h3 className="text-white font-semibold mb-2">{f.title}</h3>
            <p className="text-slate-500 text-sm leading-relaxed">{f.desc}</p>
          </div>)}
        </div>
      </div>
    </section>
    <section className="py-20 px-6 bg-gradient-to-b from-transparent to-indigo-950/20">
      <div className="max-w-7xl mx-auto">
        <h2 className="text-4xl font-bold text-white text-center mb-12">Loved by <span className="text-gradient">Developers</span></h2>
        <div className="grid grid-cols-1 md:grid-cols-3 gap-6">{TESTIMONIALS.map(t => <TestimonialCard key={t.id} testimonial={t} />)}</div>
      </div>
    </section>
    <section className="py-20 px-6">
      <div className="max-w-3xl mx-auto text-center">
        <h2 className="text-4xl md:text-5xl font-bold text-white mb-6">Ready to <span className="text-gradient">Scale Up?</span></h2>
        <p className="text-slate-400 text-lg mb-8">Join 10,000+ companies building with {"{{SITE_NAME}}"}. Start free, scale as you grow.</p>
        <div className="flex flex-wrap gap-4 justify-center">
          <Link to="/pricing"><Button size="lg">Start Free Trial</Button></Link>
          <Link to="/contact"><Button variant="secondary" size="lg">Talk to Sales</Button></Link>
        </div>
      </div>
    </section>
    <div className="border-t border-indigo-500/10"><NewsletterSection /></div>
  </div>;
}
''',
"frontend/src/pages/Features.tsx": '''import React, { useState } from "react";
import SEO from "../components/layout/SEO";
import Badge from "../components/ui/Badge";

const FEATURE_GROUPS = [
  {
    category: "Performance",
    icon: "⚡",
    items: [
      { title: "Global CDN", desc: "Serve content from 200+ edge locations worldwide for sub-50ms load times." },
      { title: "Auto-scaling", desc: "Automatically scale from 0 to millions of requests without configuration." },
      { title: "99.99% Uptime SLA", desc: "Industry-leading reliability backed by financial guarantees." },
      { title: "Edge Computing", desc: "Run code at the edge for the fastest possible response times." },
    ]
  },
  {
    category: "Security",
    icon: "🔒",
    items: [
      { title: "SOC 2 Type II", desc: "Independently audited security controls and procedures." },
      { title: "End-to-End Encryption", desc: "All data encrypted at rest and in transit using AES-256." },
      { title: "RBAC & SSO", desc: "Fine-grained role-based access control with SAML/OIDC SSO." },
      { title: "Audit Logs", desc: "Complete audit trail for every action taken in your account." },
    ]
  },
  {
    category: "Analytics",
    icon: "📊",
    items: [
      { title: "Real-time Dashboards", desc: "Live metrics updated every second with customizable views." },
      { title: "Custom Reports", desc: "Build and share reports with drag-and-drop ease." },
      { title: "AI Insights", desc: "Machine learning powered anomaly detection and trend prediction." },
      { title: "Data Export", desc: "Export all data to CSV, JSON, or connect via SQL." },
    ]
  },
];

export default function Features() {
  const [active, setActive] = useState(0);
  const group = FEATURE_GROUPS[active];
  return <div className="min-h-screen py-12 px-6">
    <SEO title="Features" />
    <div className="max-w-7xl mx-auto">
      <div className="text-center mb-16">
        <Badge variant="primary" className="mb-4">Features</Badge>
        <h1 className="text-5xl font-bold text-white mb-4">Built for <span className="text-gradient">Modern Teams</span></h1>
        <p className="text-slate-400 max-w-2xl mx-auto text-lg">Every feature designed with developer experience and team productivity in mind.</p>
      </div>
      <div className="flex justify-center gap-3 mb-12 flex-wrap">
        {FEATURE_GROUPS.map((g, i) => <button key={g.category} onClick={() => setActive(i)} className={`flex items-center gap-2 px-5 py-2.5 rounded-xl text-sm font-medium transition-all ${active === i ? "bg-indigo-600 text-white shadow-lg shadow-indigo-500/25" : "card text-slate-400 hover:text-white"}`}>
          {g.icon} {g.category}
        </button>)}
      </div>
      <div className="grid grid-cols-1 md:grid-cols-2 gap-5 max-w-4xl mx-auto">
        {group.items.map((item, i) => <div key={item.title} className="card p-6 hover-lift hover:border-indigo-500/30 transition-all animate-fadeInUp" style={{ animationDelay: `${i * 0.1}s` }}>
          <div className="text-3xl mb-3">{["✓", "⚡", "🔗", "🚀"][i]}</div>
          <h3 className="text-white font-semibold mb-2">{item.title}</h3>
          <p className="text-slate-500 text-sm leading-relaxed">{item.desc}</p>
        </div>)}
      </div>
    </div>
  </div>;
}
''',
"frontend/src/pages/Pricing.tsx": '''import React, { useState } from "react";
import { Link } from "react-router-dom";
import SEO from "../components/layout/SEO";
import Button from "../components/ui/Button";
import Badge from "../components/ui/Badge";
import { PricingPlan } from "../types";

const PLANS: PricingPlan[] = [
  { id: "starter", name: "Starter", price: 0, period: "month", description: "Perfect for side projects and MVPs.", features: ["5,000 API calls/month", "1 team member", "Community support", "Basic analytics", "99.9% uptime SLA"], cta: "Start Free", featured: false },
  { id: "pro", name: "Pro", price: 49, period: "month", description: "For growing teams and production apps.", features: ["100K API calls/month", "10 team members", "Priority email support", "Advanced analytics", "99.99% uptime SLA", "Custom domains", "API access"], cta: "Start Free Trial", featured: true },
  { id: "enterprise", name: "Enterprise", price: 199, period: "month", description: "For large teams with enterprise needs.", features: ["Unlimited API calls", "Unlimited members", "24/7 dedicated support", "Custom analytics", "99.999% uptime SLA", "SSO & SAML", "SLA guarantee", "On-premise option"], cta: "Contact Sales", featured: false },
];

export default function Pricing() {
  const [annual, setAnnual] = useState(false);
  return <div className="min-h-screen py-12 px-6">
    <SEO title="Pricing" />
    <div className="max-w-6xl mx-auto">
      <div className="text-center mb-12">
        <Badge variant="primary" className="mb-4">Pricing</Badge>
        <h1 className="text-5xl font-bold text-white mb-4">Simple, <span className="text-gradient">Transparent Pricing</span></h1>
        <p className="text-slate-400 max-w-xl mx-auto">No hidden fees. No surprises. Cancel anytime.</p>
        <div className="flex items-center justify-center gap-3 mt-6">
          <span className={`text-sm ${!annual ? "text-white" : "text-slate-500"}`}>Monthly</span>
          <button onClick={() => setAnnual(!annual)} className={`relative w-12 h-6 rounded-full transition-colors ${annual ? "bg-indigo-600" : "bg-slate-700"}`}>
            <div className={`absolute top-1 w-4 h-4 rounded-full bg-white transition-all ${annual ? "left-7" : "left-1"}`} />
          </button>
          <span className={`text-sm ${annual ? "text-white" : "text-slate-500"}`}>Annual <Badge variant="success">Save 20%</Badge></span>
        </div>
      </div>
      <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
        {PLANS.map(plan => <div key={plan.id} className={`relative rounded-2xl p-7 flex flex-col ${plan.featured ? "bg-gradient-to-b from-indigo-600/20 to-purple-600/10 border-2 border-indigo-500/50 shadow-xl shadow-indigo-500/20" : "card"}`}>
          {plan.featured && <div className="absolute -top-3 left-1/2 -translate-x-1/2"><Badge variant="primary">Most Popular</Badge></div>}
          <div className="mb-6">
            <h3 className="text-white font-bold text-xl mb-1">{plan.name}</h3>
            <p className="text-slate-500 text-sm mb-4">{plan.description}</p>
            <div className="flex items-baseline gap-1">
              {plan.price === 0 ? <span className="text-4xl font-bold text-white">Free</span> : <>
                <span className="text-slate-400 text-sm">$</span>
                <span className="text-4xl font-bold text-white">{annual ? Math.round(plan.price * 0.8) : plan.price}</span>
                <span className="text-slate-400 text-sm">/{plan.period}</span>
              </>}
            </div>
          </div>
          <ul className="flex flex-col gap-3 flex-1 mb-6">
            {plan.features.map(f => <li key={f} className="flex items-start gap-2 text-slate-300 text-sm">
              <span className="text-indigo-400 mt-0.5 flex-shrink-0">✓</span>{f}
            </li>)}
          </ul>
          <Link to="/contact">
            <Button variant={plan.featured ? "primary" : "secondary"} className="w-full">{plan.cta}</Button>
          </Link>
        </div>)}
      </div>
      <div className="mt-12 text-center card p-8 max-w-3xl mx-auto">
        <h3 className="text-white font-bold text-xl mb-2">Questions about pricing?</h3>
        <p className="text-slate-400 text-sm mb-4">Talk to our team for volume discounts, educational pricing, or non-profit plans.</p>
        <Link to="/contact"><Button variant="outline">Contact Sales</Button></Link>
      </div>
    </div>
  </div>;
}
''',
"frontend/src/pages/Blog.tsx": '''import React, { useState } from "react";
import { Link } from "react-router-dom";
import SEO from "../components/layout/SEO";
import Badge from "../components/ui/Badge";
import { BlogPost } from "../types";

const POSTS: BlogPost[] = [
  { id: "1", title: "Building Scalable APIs: Lessons from 1 Billion Requests", excerpt: "What we learned scaling our API infrastructure from 0 to 1B+ requests per month.", content: "", author: "Alex Chen", authorAvatar: "https://images.unsplash.com/photo-1535713875002-d1d0cf377fde?w=80&q=80", date: "2024-01-20", readTime: "8 min read", category: "Engineering", image: "https://images.unsplash.com/photo-1558655146-d09347e92766?w=600&q=80", tags: ["api", "scale", "engineering"] },
  { id: "2", title: "The Future of Developer Experience in 2024", excerpt: "How AI, edge computing, and new paradigms are reshaping how developers build.", content: "", author: "Sarah Kim", authorAvatar: "https://images.unsplash.com/photo-1494790108377-be9c29b29330?w=80&q=80", date: "2024-01-15", readTime: "6 min read", category: "Product", image: "https://images.unsplash.com/photo-1633356122544-f134324a6cee?w=600&q=80", tags: ["dx", "product", "ai"] },
  { id: "3", title: "Why We Chose Edge-First Architecture", excerpt: "A deep dive into our decision to go edge-first and the trade-offs we accepted.", content: "", author: "James Park", authorAvatar: "https://images.unsplash.com/photo-1507003211169-0a1dd7228f2d?w=80&q=80", date: "2024-01-10", readTime: "10 min read", category: "Engineering", image: "https://images.unsplash.com/photo-1451187580459-43490279c0fa?w=600&q=80", tags: ["edge", "architecture"] },
];

const CATEGORIES = ["All", "Engineering", "Product", "Company"];

export default function Blog() {
  const [cat, setCat] = useState("All");
  const filtered = POSTS.filter(p => cat === "All" || p.category === cat);
  return <div className="min-h-screen py-12 px-6">
    <SEO title="Blog" />
    <div className="max-w-5xl mx-auto">
      <div className="text-center mb-12">
        <Badge variant="info" className="mb-4">Blog</Badge>
        <h1 className="text-5xl font-bold text-white mb-4">{"{{SITE_NAME}}"} <span className="text-gradient">Stories</span></h1>
        <p className="text-slate-400">Engineering deep dives, product updates, and company news.</p>
      </div>
      <div className="flex flex-wrap gap-2 justify-center mb-10">
        {CATEGORIES.map(c => <button key={c} onClick={() => setCat(c)} className={`px-4 py-2 rounded-xl text-sm font-medium transition-all ${cat === c ? "bg-indigo-600 text-white" : "card text-slate-400 hover:text-white"}`}>{c}</button>)}
      </div>
      <div className="grid grid-cols-1 gap-8">
        {filtered.map((post, i) => <article key={post.id} className={`card overflow-hidden hover-lift hover:border-indigo-500/30 transition-all ${i === 0 ? "grid md:grid-cols-2" : "grid md:grid-cols-3"}`}>
          <div className={`overflow-hidden ${i === 0 ? "h-64 md:h-auto" : "h-48"}`}>
            <img src={post.image} alt={post.title} className="w-full h-full object-cover transition-transform duration-500 hover:scale-105" />
          </div>
          <div className={`p-6 flex flex-col ${i === 0 ? "" : "md:col-span-2"}`}>
            <div className="flex items-center gap-3 mb-3">
              <Badge variant="info">{post.category}</Badge>
              <span className="text-slate-600 text-xs">{post.readTime}</span>
            </div>
            <h2 className={`text-white font-bold mb-3 hover:text-indigo-400 cursor-pointer ${i === 0 ? "text-2xl" : "text-xl"}`}>{post.title}</h2>
            <p className="text-slate-500 text-sm leading-relaxed mb-4 flex-1">{post.excerpt}</p>
            <div className="flex items-center gap-3 pt-4 border-t border-white/5">
              <img src={post.authorAvatar} alt={post.author} className="w-8 h-8 rounded-full object-cover" />
              <div>
                <p className="text-white text-sm font-medium">{post.author}</p>
                <p className="text-slate-600 text-xs">{post.date}</p>
              </div>
            </div>
          </div>
        </article>)}
      </div>
    </div>
  </div>;
}
''',
"frontend/src/pages/About.tsx": '''import React from "react";
import SEO from "../components/layout/SEO";
import AnimatedCounter from "../components/sections/AnimatedCounter";
import Badge from "../components/ui/Badge";

const TEAM = [
  { name: "Alexandra Chen", role: "Co-founder & CEO", avatar: "https://images.unsplash.com/photo-1494790108377-be9c29b29330?w=300&q=80", bio: "Former VP Engineering at Google. 15 years building developer tools." },
  { name: "Marcus Williams", role: "Co-founder & CTO", avatar: "https://images.unsplash.com/photo-1507003211169-0a1dd7228f2d?w=300&q=80", bio: "Previously led infrastructure at Stripe. Distributed systems expert." },
  { name: "Sofia Reyes", role: "Head of Design", avatar: "https://images.unsplash.com/photo-1438761681033-6461ffad8d80?w=300&q=80", bio: "Former design lead at Figma. Passionate about developer experience." },
];

export default function About() {
  return <div className="min-h-screen py-12 px-6">
    <SEO title="About" />
    <div className="max-w-7xl mx-auto">
      <div className="text-center mb-20">
        <Badge variant="primary" className="mb-4">About Us</Badge>
        <h1 className="text-5xl md:text-6xl font-bold text-white mb-6">We're Building the <span className="text-gradient">Future of Software</span></h1>
        <p className="text-slate-400 text-xl max-w-3xl mx-auto leading-relaxed">{"{{DESCRIPTION}}"}</p>
      </div>
      <div className="grid grid-cols-2 md:grid-cols-4 gap-5 mb-20">
        {[{ end: 10000, suffix: "+", label: "Companies" }, { end: 50, suffix: "M+", label: "API Calls/Day" }, { end: 99.99, suffix: "%", label: "Uptime", decimals: 2 }, { end: 150, suffix: "+", label: "Countries" }].map(({ end, suffix, label, decimals }) => (
          <div key={label} className="card p-6 text-center">
            <p className="text-3xl font-bold text-gradient mb-1"><AnimatedCounter end={end} suffix={suffix} decimals={decimals} /></p>
            <p className="text-slate-500 text-sm">{label}</p>
          </div>
        ))}
      </div>
      <h2 className="text-4xl font-bold text-white text-center mb-12">The Team <span className="text-gradient">Behind It</span></h2>
      <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
        {TEAM.map(m => <div key={m.name} className="card p-6 text-center hover-lift hover:border-indigo-500/30 transition-all">
          <img src={m.avatar} alt={m.name} className="w-24 h-24 rounded-full object-cover mx-auto mb-4 ring-4 ring-indigo-500/20" />
          <h3 className="text-white font-bold text-lg">{m.name}</h3>
          <p className="text-indigo-400 text-sm mb-3">{m.role}</p>
          <p className="text-slate-500 text-sm">{m.bio}</p>
        </div>)}
      </div>
    </div>
  </div>;
}
''',
"frontend/src/pages/Contact.tsx": '''import React, { useState } from "react";
import SEO from "../components/layout/SEO";
import Button from "../components/ui/Button";
import Input from "../components/ui/Input";
import Textarea from "../components/ui/Textarea";
import Toast from "../components/ui/Toast";
import Badge from "../components/ui/Badge";

export default function Contact() {
  const [form, setForm] = useState({ name: "", email: "", subject: "", message: "" });
  const [loading, setLoading] = useState(false);
  const [toast, setToast] = useState<{ message: string; type: "success" | "error" } | null>(null);

  const submit = async (e: React.FormEvent) => {
    e.preventDefault(); setLoading(true);
    try {
      const r = await fetch("/api/v1/contact", { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify(form) });
      const d = await r.json();
      setToast({ message: d.message || "Message sent!", type: r.ok ? "success" : "error" });
      if (r.ok) setForm({ name: "", email: "", subject: "", message: "" });
    } catch { setToast({ message: "Network error.", type: "error" }); }
    finally { setLoading(false); }
  };

  return <div className="min-h-screen py-12 px-6">
    <SEO title="Contact" />
    {toast && <Toast message={toast.message} type={toast.type} onClose={() => setToast(null)} />}
    <div className="max-w-5xl mx-auto">
      <div className="text-center mb-16">
        <Badge variant="primary" className="mb-4">Contact</Badge>
        <h1 className="text-5xl font-bold text-white mb-4">Get in <span className="text-gradient">Touch</span></h1>
        <p className="text-slate-400">Questions, partnerships, or feedback — we'd love to hear from you.</p>
      </div>
      <div className="grid grid-cols-1 lg:grid-cols-2 gap-8">
        <div className="flex flex-col gap-5">
          {[{ icon: "📧", title: "Email us", value: "{{EMAIL}}", sub: "We reply within 24 hours" }, { icon: "📞", title: "Call us", value: "{{PHONE}}", sub: "Mon-Fri 9am-6pm PST" }, { icon: "📍", title: "Office", value: "{{ADDRESS}}", sub: "Come visit us" }].map(item => (
            <div key={item.title} className="card p-5 flex gap-4 hover:border-indigo-500/30 transition-all">
              <div className="text-2xl">{item.icon}</div>
              <div><p className="text-white font-semibold">{item.title}</p><p className="text-indigo-400 text-sm">{item.value}</p><p className="text-slate-500 text-xs">{item.sub}</p></div>
            </div>
          ))}
        </div>
        <div className="card p-7">
          <h2 className="text-2xl font-bold text-white mb-6">Send a Message</h2>
          <form onSubmit={submit} className="flex flex-col gap-4">
            <div className="grid grid-cols-2 gap-4">
              <Input label="Name" value={form.name} onChange={e => setForm(f => ({ ...f, name: e.target.value }))} required />
              <Input label="Email" type="email" value={form.email} onChange={e => setForm(f => ({ ...f, email: e.target.value }))} required />
            </div>
            <Input label="Subject" value={form.subject} onChange={e => setForm(f => ({ ...f, subject: e.target.value }))} placeholder="How can we help?" />
            <Textarea label="Message" value={form.message} onChange={e => setForm(f => ({ ...f, message: e.target.value }))} required />
            <Button type="submit" loading={loading}>Send Message →</Button>
          </form>
        </div>
      </div>
    </div>
  </div>;
}
''',
}



# ─────────────────────────────────────────────────────────────────────────────
# TEMPLATE 3: PORTFOLIO (Midnight + electric green, 3D cards)
# ─────────────────────────────────────────────────────────────────────────────

PORTFOLIO_TEMPLATE: Dict[str, str] = {
"frontend/src/index.css": '''@tailwind base;
@tailwind components;
@tailwind utilities;

@layer base {
  * { box-sizing: border-box; margin: 0; padding: 0; }
  html { scroll-behavior: smooth; }
  body { font-family: "Space Grotesk", monospace, sans-serif; -webkit-font-smoothing: antialiased; background: #030712; color: #d1fae5; }
  ::-webkit-scrollbar { width: 6px; }
  ::-webkit-scrollbar-track { background: #030712; }
  ::-webkit-scrollbar-thumb { background: #065f46; border-radius: 3px; }
}

@layer components {
  .text-gradient { background: linear-gradient(135deg, #34d399, #6ee7b7); -webkit-background-clip: text; -webkit-text-fill-color: transparent; background-clip: text; }
  .glass { background: rgba(3, 7, 18, 0.8); backdrop-filter: blur(12px); border: 1px solid rgba(52, 211, 153, 0.15); }
  .card { background: rgba(6, 12, 24, 0.8); border: 1px solid rgba(52, 211, 153, 0.1); border-radius: 1rem; }
  .hover-lift { transition: transform 0.3s ease, box-shadow 0.3s ease; }
  .hover-lift:hover { transform: translateY(-6px); box-shadow: 0 25px 50px rgba(52,211,153,0.1); }
  .glow { box-shadow: 0 0 30px rgba(52, 211, 153, 0.2); }
  .terminal { font-family: "Courier New", monospace; }
}
''',
"frontend/src/App.tsx": '''import React from "react";
import { BrowserRouter, Routes, Route, Link, useLocation } from "react-router-dom";
import { AppProvider } from "./contexts/AppContext";
import ScrollToTop from "./components/layout/ScrollToTop";
import PageTransition from "./components/layout/PageTransition";
import Home from "./pages/Home";
import Work from "./pages/Work";
import Skills from "./pages/Skills";
import Blog from "./pages/Blog";
import Resume from "./pages/Resume";
import Contact from "./pages/Contact";
import { useScrollPosition } from "./hooks/useScrollPosition";

function NavBar() {
  const [open, setOpen] = React.useState(false);
  const { isScrolled } = useScrollPosition();
  const loc = useLocation();
  const links = [{ href: "/", label: "Home" }, { href: "/work", label: "Work" }, { href: "/skills", label: "Skills" }, { href: "/blog", label: "Blog" }, { href: "/resume", label: "Resume" }];
  return <nav className={`fixed top-0 left-0 right-0 z-50 transition-all duration-300 ${isScrolled ? "glass shadow-lg shadow-emerald-500/5" : "bg-transparent"}`}>
    <div className="max-w-6xl mx-auto px-6 py-4 flex items-center justify-between">
      <Link to="/" className="flex items-center gap-2">
        <span className="text-emerald-400 font-bold text-lg terminal">&gt; {"{{SITE_NAME}}"}<span className="animate-pulse">_</span></span>
      </Link>
      <div className="hidden md:flex items-center gap-6">
        {links.map(({ href, label }) => <Link key={href} to={href} className={`text-sm font-medium transition-colors terminal ${loc.pathname === href ? "text-emerald-400" : "text-emerald-900 hover:text-emerald-400"}`}>{label}</Link>)}
        <Link to="/contact" className="px-5 py-2.5 rounded border border-emerald-500 text-emerald-400 text-sm font-semibold hover:bg-emerald-500 hover:text-black transition-all">Hire Me</Link>
      </div>
      <button className="md:hidden text-emerald-400 p-2" onClick={() => setOpen(!open)}>
        <svg className="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d={open ? "M6 18L18 6M6 6l12 12" : "M4 6h16M4 12h16M4 18h16"} /></svg>
      </button>
    </div>
    {open && <div className="md:hidden glass border-t border-emerald-500/10 px-6 py-4 flex flex-col gap-3">
      {links.map(({ href, label }) => <Link key={href} to={href} className="text-emerald-800 hover:text-emerald-400 font-medium py-2 terminal" onClick={() => setOpen(false)}>{label}</Link>)}
      <Link to="/contact" className="text-emerald-400 font-semibold py-2 terminal" onClick={() => setOpen(false)}>Hire Me →</Link>
    </div>}
  </nav>;
}

export default function App() {
  return <AppProvider>
    <BrowserRouter>
      <div className="min-h-screen bg-[#030712]">
        <NavBar /><ScrollToTop />
        <main className="pt-16"><PageTransition><Routes>
          <Route path="/" element={<Home />} />
          <Route path="/work" element={<Work />} />
          <Route path="/skills" element={<Skills />} />
          <Route path="/blog" element={<Blog />} />
          <Route path="/resume" element={<Resume />} />
          <Route path="/contact" element={<Contact />} />
        </Routes></PageTransition></main>
        <footer className="border-t border-emerald-500/10 py-8 px-6 mt-8">
          <div className="max-w-6xl mx-auto flex flex-col md:flex-row justify-between items-center gap-4">
            <p className="text-emerald-900 text-sm terminal">&gt; Built with React + FastAPI | © 2024 {"{{SITE_NAME}}"}</p>
            <div className="flex gap-4">{["GitHub", "LinkedIn", "Twitter"].map(s => <a key={s} href="#" className="text-emerald-900 hover:text-emerald-400 text-sm terminal transition-colors">{s}</a>)}</div>
          </div>
        </footer>
      </div>
    </BrowserRouter>
  </AppProvider>;
}
''',
"frontend/src/pages/Home.tsx": '''import React, { useEffect, useState } from "react";
import { Link } from "react-router-dom";
import SEO from "../components/layout/SEO";
import AnimatedCounter from "../components/sections/AnimatedCounter";
import Button from "../components/ui/Button";
import Badge from "../components/ui/Badge";

const FEATURED_PROJECTS = [
  { title: "NeuralFlow", desc: "AI-powered data pipeline platform handling 1B+ events/day.", tags: ["Python", "React", "Kubernetes"], img: "https://images.unsplash.com/photo-1558655146-d09347e92766?w=600&q=80", link: "#" },
  { title: "CryptoVault", desc: "Secure DeFi wallet with multi-chain support and hardware integration.", tags: ["TypeScript", "Rust", "Web3"], img: "https://images.unsplash.com/photo-1639762681485-074b7f938ba0?w=600&q=80", link: "#" },
  { title: "PixelForge", desc: "Real-time collaborative design tool used by 50K+ designers.", tags: ["WebGL", "Node.js", "Redis"], img: "https://images.unsplash.com/photo-1611162617474-5b21e879e113?w=600&q=80", link: "#" },
];

const SKILLS_PREVIEW = ["TypeScript", "Python", "React", "Node.js", "FastAPI", "PostgreSQL", "Redis", "Kubernetes", "AWS", "WebGL", "Rust", "GraphQL"];

function TypewriterText({ texts }: { texts: string[] }) {
  const [idx, setIdx] = useState(0);
  const [char, setChar] = useState(0);
  const [deleting, setDeleting] = useState(false);
  const [display, setDisplay] = useState("");

  useEffect(() => {
    const t = setTimeout(() => {
      if (!deleting && char < texts[idx].length) { setDisplay(texts[idx].slice(0, char + 1)); setChar(c => c + 1); }
      else if (deleting && char > 0) { setDisplay(texts[idx].slice(0, char - 1)); setChar(c => c - 1); }
      else if (!deleting && char === texts[idx].length) { setTimeout(() => setDeleting(true), 1500); }
      else if (deleting && char === 0) { setDeleting(false); setIdx(i => (i + 1) % texts.length); }
    }, deleting ? 40 : 80);
    return () => clearTimeout(t);
  }, [char, deleting, idx, texts]);

  return <span className="text-emerald-400">{display}<span className="animate-pulse">|</span></span>;
}

export default function Home() {
  return <div>
    <SEO title="Home" description="{{TAGLINE}}" />
    <section className="relative min-h-screen flex items-center overflow-hidden">
      <div className="absolute inset-0 pointer-events-none">
        <div className="absolute top-1/3 left-1/4 w-96 h-96 bg-emerald-500/5 rounded-full blur-3xl" />
        <div className="absolute bottom-1/4 right-1/3 w-64 h-64 bg-emerald-400/5 rounded-full blur-3xl" />
        <div className="absolute inset-0" style={{ backgroundImage: "radial-gradient(rgba(52,211,153,0.04) 1px, transparent 1px)", backgroundSize: "24px 24px" }} />
      </div>
      <div className="relative max-w-6xl mx-auto px-6 pt-20 pb-24 grid grid-cols-1 lg:grid-cols-2 gap-16 items-center">
        <div>
          <div className="card px-4 py-2 inline-block mb-6 terminal text-sm text-emerald-600">
            <span className="text-emerald-400">$</span> whoami
          </div>
          <h1 className="text-5xl md:text-7xl font-bold text-white leading-tight mb-4">
            Hi, I'm<br /><TypewriterText texts={["{"+"{'{{SITE_NAME}}'}"+"}","a Developer","a Creator","a Problem Solver"]} />
          </h1>
          <p className="text-emerald-800 text-lg leading-relaxed mb-8">{"{{TAGLINE}}"}<br />I build things that live on the internet.</p>
          <div className="flex flex-wrap gap-3 mb-8">
            {["Full-Stack", "AI/ML", "Open Source"].map(tag => <Badge key={tag} variant="success">{tag}</Badge>)}
          </div>
          <div className="flex flex-wrap gap-4">
            <Link to="/work"><Button variant="primary" size="lg" className="bg-emerald-500 hover:bg-emerald-400 text-black font-bold">View My Work →</Button></Link>
            <Link to="/contact"><Button variant="outline" size="lg" className="border-emerald-500 text-emerald-400 hover:bg-emerald-500 hover:text-black">Get In Touch</Button></Link>
          </div>
        </div>
        <div className="relative">
          <div className="card p-5 terminal text-sm">
            <div className="flex items-center gap-2 mb-4"><div className="w-3 h-3 rounded-full bg-red-500" /><div className="w-3 h-3 rounded-full bg-yellow-500" /><div className="w-3 h-3 rounded-full bg-emerald-500" /><span className="text-emerald-900 text-xs ml-1">profile.json</span></div>
            <div className="text-emerald-600 leading-relaxed text-xs">
              <p><span className="text-emerald-400">{"{"}</span></p>
              <p className="ml-4"><span className="text-blue-400">"name"</span>: <span className="text-yellow-400">"{"{{SITE_NAME}}"}"</span>,</p>
              <p className="ml-4"><span className="text-blue-400">"role"</span>: <span className="text-yellow-400">"Full-Stack Engineer"</span>,</p>
              <p className="ml-4"><span className="text-blue-400">"experience"</span>: <span className="text-orange-400">7</span>,</p>
              <p className="ml-4"><span className="text-blue-400">"projects"</span>: <span className="text-orange-400">50</span><span className="text-emerald-400">+</span>,</p>
              <p className="ml-4"><span className="text-blue-400">"available"</span>: <span className="text-emerald-400">true</span>,</p>
              <p className="ml-4"><span className="text-blue-400">"email"</span>: <span className="text-yellow-400">"{"{{EMAIL}}"}"</span></p>
              <p><span className="text-emerald-400">{"}"}</span></p>
            </div>
          </div>
          <div className="mt-4 grid grid-cols-3 gap-3">
            {[{ end: 7, suffix: "+", label: "Years" }, { end: 50, suffix: "+", label: "Projects" }, { end: 20, suffix: "K+", label: "Stars" }].map(({ end, suffix, label }) => (
              <div key={label} className="card p-3 text-center">
                <p className="text-2xl font-bold text-emerald-400 terminal"><AnimatedCounter end={end} suffix={suffix} /></p>
                <p className="text-emerald-900 text-xs">{label}</p>
              </div>
            ))}
          </div>
        </div>
      </div>
    </section>
    <section className="py-4 px-6 border-y border-emerald-500/10 overflow-hidden">
      <div className="flex gap-6 animate-marquee whitespace-nowrap" style={{ animation: "scroll 25s linear infinite" }}>
        {[...SKILLS_PREVIEW, ...SKILLS_PREVIEW].map((s, i) => <span key={i} className="text-emerald-900 text-sm terminal px-4">{"<"}{s}{" />"}</span>)}
      </div>
    </section>
    <section className="py-20 px-6">
      <div className="max-w-6xl mx-auto">
        <div className="flex items-center gap-3 mb-12">
          <span className="text-emerald-400 terminal">// </span>
          <h2 className="text-4xl font-bold text-white">Featured <span className="text-gradient">Projects</span></h2>
        </div>
        <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
          {FEATURED_PROJECTS.map((p, i) => <div key={p.title} className="card overflow-hidden hover-lift hover:border-emerald-500/30 transition-all group animate-fadeInUp" style={{ animationDelay: `${i * 0.1}s` }}>
            <div className="h-48 overflow-hidden"><img src={p.img} alt={p.title} className="w-full h-full object-cover transition-transform duration-500 group-hover:scale-110" /></div>
            <div className="p-5">
              <h3 className="text-white font-bold text-lg mb-2">{p.title}</h3>
              <p className="text-emerald-900 text-sm mb-4">{p.desc}</p>
              <div className="flex flex-wrap gap-2">{p.tags.map(t => <span key={t} className="px-2 py-1 rounded bg-emerald-500/10 text-emerald-400 text-xs terminal">{t}</span>)}</div>
            </div>
          </div>)}
        </div>
        <div className="text-center mt-8"><Link to="/work"><Button variant="outline" className="border-emerald-500 text-emerald-400 hover:bg-emerald-500 hover:text-black">View All Projects →</Button></Link></div>
      </div>
    </section>
  </div>;
}
''',
"frontend/src/pages/Work.tsx": '''import React, { useState } from "react";
import SEO from "../components/layout/SEO";
import Badge from "../components/ui/Badge";
import { Project } from "../types";

const PROJECTS: Project[] = [
  { id: "1", title: "NeuralFlow", description: "AI-powered data pipeline platform. Built distributed processing engine handling 1B+ events/day with sub-100ms latency. Used by 200+ enterprise clients.", image: "https://images.unsplash.com/photo-1558655146-d09347e92766?w=600&q=80", tags: ["Python", "React", "Kubernetes", "Apache Kafka"], link: "#", github: "#", featured: true },
  { id: "2", title: "CryptoVault", description: "Multi-chain DeFi wallet with hardware wallet integration. Supports 50+ blockchains and has processed $500M+ in transactions securely.", image: "https://images.unsplash.com/photo-1639762681485-074b7f938ba0?w=600&q=80", tags: ["TypeScript", "Rust", "Web3.js", "Solidity"], link: "#", github: "#", featured: true },
  { id: "3", title: "PixelForge", description: "Real-time collaborative design tool with WebGL rendering. 50K+ active designers, 99.99% uptime, acquired for $5M.", image: "https://images.unsplash.com/photo-1611162617474-5b21e879e113?w=600&q=80", tags: ["WebGL", "Node.js", "Redis", "WebSockets"], link: "#", github: "#", featured: true },
  { id: "4", title: "DevMetrics", description: "Engineering analytics platform for team performance insights. Integrates with GitHub, Jira, Slack. Used by 500+ dev teams.", image: "https://images.unsplash.com/photo-1551288049-bebda4e38f71?w=600&q=80", tags: ["Go", "React", "ClickHouse", "GraphQL"], link: "#", github: "#", featured: false },
  { id: "5", title: "CloudInfra CLI", description: "Open-source CLI tool for cloud infrastructure management. 10K+ GitHub stars, 50K+ downloads/month.", image: "https://images.unsplash.com/photo-1629654297299-c8506221ca97?w=600&q=80", tags: ["Python", "Terraform", "AWS", "GCP"], link: "#", github: "#", featured: false },
  { id: "6", title: "APIGateway Pro", description: "High-performance API gateway with rate limiting, auth, and analytics. Handles 10M+ requests/day.", image: "https://images.unsplash.com/photo-1558494949-ef010cbdcc31?w=600&q=80", tags: ["Go", "nginx", "Redis", "Prometheus"], link: "#", github: "#", featured: false },
];

const FILTERS = ["All", "Featured", "Web", "Infra", "Open Source"];

export default function Work() {
  const [filter, setFilter] = useState("All");
  const filtered = filter === "Featured" ? PROJECTS.filter(p => p.featured) : PROJECTS;
  return <div className="min-h-screen py-12 px-6">
    <SEO title="Work" />
    <div className="max-w-6xl mx-auto">
      <div className="mb-12">
        <div className="flex items-center gap-3 mb-4"><span className="text-emerald-400 terminal">// </span><h1 className="text-5xl font-bold text-white">My <span className="text-gradient">Work</span></h1></div>
        <p className="text-emerald-900 max-w-2xl">{"{{DESCRIPTION}}"}</p>
      </div>
      <div className="flex flex-wrap gap-2 mb-10">
        {FILTERS.map(f => <button key={f} onClick={() => setFilter(f)} className={`px-4 py-2 rounded border text-sm font-medium terminal transition-all ${filter === f ? "bg-emerald-500 border-emerald-500 text-black" : "border-emerald-500/20 text-emerald-900 hover:border-emerald-500 hover:text-emerald-400"}`}>{f}</button>)}
      </div>
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-5">
        {filtered.map((p, i) => <div key={p.id} className="card overflow-hidden hover-lift hover:border-emerald-500/30 transition-all group animate-fadeInUp" style={{ animationDelay: `${i * 0.08}s` }}>
          <div className="h-48 overflow-hidden relative">
            <img src={p.image} alt={p.title} className="w-full h-full object-cover transition-transform duration-500 group-hover:scale-110" />
            {p.featured && <div className="absolute top-3 left-3"><Badge variant="success">Featured</Badge></div>}
          </div>
          <div className="p-5">
            <h3 className="text-white font-bold text-lg mb-2">{p.title}</h3>
            <p className="text-emerald-900 text-sm mb-4 leading-relaxed">{p.description}</p>
            <div className="flex flex-wrap gap-1.5 mb-4">{p.tags.map(t => <span key={t} className="px-2 py-0.5 rounded bg-emerald-500/10 text-emerald-400 text-xs terminal">{t}</span>)}</div>
            <div className="flex gap-3">
              {p.link && <a href={p.link} className="text-emerald-400 text-xs hover:underline terminal">↗ Live</a>}
              {p.github && <a href={p.github} className="text-emerald-700 text-xs hover:text-emerald-400 terminal">⌥ GitHub</a>}
            </div>
          </div>
        </div>)}
      </div>
    </div>
  </div>;
}
''',
"frontend/src/pages/Skills.tsx": '''import React from "react";
import SEO from "../components/layout/SEO";

const SKILL_GROUPS = [
  { category: "Frontend", icon: "🎨", skills: [{ name: "React/Next.js", level: 95 }, { name: "TypeScript", level: 90 }, { name: "WebGL/Three.js", level: 80 }, { name: "Tailwind CSS", level: 95 }, { name: "GraphQL", level: 85 }] },
  { category: "Backend", icon: "⚙️", skills: [{ name: "Python/FastAPI", level: 95 }, { name: "Node.js", level: 90 }, { name: "Go", level: 80 }, { name: "Rust", level: 70 }, { name: "PostgreSQL", level: 90 }] },
  { category: "DevOps/Cloud", icon: "☁️", skills: [{ name: "Kubernetes", level: 85 }, { name: "AWS/GCP", level: 88 }, { name: "Docker", level: 92 }, { name: "Terraform", level: 80 }, { name: "CI/CD", level: 90 }] },
  { category: "AI/ML", icon: "🤖", skills: [{ name: "PyTorch", level: 75 }, { name: "LangChain", level: 80 }, { name: "OpenAI APIs", level: 90 }, { name: "Vector DBs", level: 78 }, { name: "MLOps", level: 72 }] },
];

export default function Skills() {
  return <div className="min-h-screen py-12 px-6">
    <SEO title="Skills" />
    <div className="max-w-5xl mx-auto">
      <div className="mb-12">
        <div className="flex items-center gap-3 mb-4"><span className="text-emerald-400 terminal">// </span><h1 className="text-5xl font-bold text-white">My <span className="text-gradient">Skills</span></h1></div>
        <p className="text-emerald-900 max-w-2xl">Technologies I use to build things.</p>
      </div>
      <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
        {SKILL_GROUPS.map(group => <div key={group.category} className="card p-6">
          <div className="flex items-center gap-3 mb-6">
            <span className="text-2xl">{group.icon}</span>
            <h2 className="text-white font-bold text-lg">{group.category}</h2>
          </div>
          <div className="flex flex-col gap-4">
            {group.skills.map(skill => <div key={skill.name}>
              <div className="flex justify-between mb-1.5">
                <span className="text-emerald-400 text-sm terminal">{skill.name}</span>
                <span className="text-emerald-900 text-xs">{skill.level}%</span>
              </div>
              <div className="h-1.5 bg-emerald-950 rounded-full overflow-hidden">
                <div className="h-full bg-gradient-to-r from-emerald-500 to-emerald-300 rounded-full transition-all duration-1000" style={{ width: `${skill.level}%` }} />
              </div>
            </div>)}
          </div>
        </div>)}
      </div>
    </div>
  </div>;
}
''',
"frontend/src/pages/Blog.tsx": '''import React from "react";
import SEO from "../components/layout/SEO";
import { BlogPost } from "../types";

const POSTS: BlogPost[] = [
  { id: "1", title: "Why I Switched from Next.js to Remix", excerpt: "After 2 years with Next.js, I moved to Remix. Here's what I learned.", content: "", author: "{{SITE_NAME}}", authorAvatar: "", date: "2024-01-20", readTime: "8 min", category: "Frontend", image: "https://images.unsplash.com/photo-1633356122544-f134324a6cee?w=600&q=80", tags: ["react", "remix", "nextjs"] },
  { id: "2", title: "Building a 1M RPS API with Go", excerpt: "A deep dive into optimizing a Go API to handle 1 million requests per second.", content: "", author: "{{SITE_NAME}}", authorAvatar: "", date: "2024-01-10", readTime: "12 min", category: "Backend", image: "https://images.unsplash.com/photo-1558494949-ef010cbdcc31?w=600&q=80", tags: ["go", "performance", "api"] },
  { id: "3", title: "The Hidden Costs of Kubernetes", excerpt: "K8s is powerful, but there are real costs teams don't talk about enough.", content: "", author: "{{SITE_NAME}}", authorAvatar: "", date: "2024-01-01", readTime: "6 min", category: "DevOps", image: "https://images.unsplash.com/photo-1629654297299-c8506221ca97?w=600&q=80", tags: ["kubernetes", "devops", "opinion"] },
];

export default function Blog() {
  return <div className="min-h-screen py-12 px-6">
    <SEO title="Blog" />
    <div className="max-w-3xl mx-auto">
      <div className="mb-12">
        <div className="flex items-center gap-3 mb-4"><span className="text-emerald-400 terminal">// </span><h1 className="text-5xl font-bold text-white">My <span className="text-gradient">Writing</span></h1></div>
        <p className="text-emerald-900">Technical articles on web dev, systems, and engineering.</p>
      </div>
      <div className="flex flex-col gap-6">
        {POSTS.map(post => <article key={post.id} className="card p-6 hover-lift hover:border-emerald-500/30 transition-all grid md:grid-cols-4 gap-5">
          <div className="md:col-span-1 h-32 rounded-xl overflow-hidden">
            <img src={post.image} alt={post.title} className="w-full h-full object-cover" />
          </div>
          <div className="md:col-span-3">
            <div className="flex items-center gap-3 mb-2">
              <span className="px-2 py-0.5 rounded bg-emerald-500/10 text-emerald-400 text-xs terminal">{post.category}</span>
              <span className="text-emerald-900 text-xs">{post.readTime} read</span>
              <span className="text-emerald-900 text-xs">{post.date}</span>
            </div>
            <h2 className="text-white font-bold text-xl mb-2 hover:text-emerald-400 cursor-pointer transition-colors">{post.title}</h2>
            <p className="text-emerald-900 text-sm leading-relaxed">{post.excerpt}</p>
          </div>
        </article>)}
      </div>
    </div>
  </div>;
}
''',
"frontend/src/pages/Resume.tsx": '''import React from "react";
import SEO from "../components/layout/SEO";
import Button from "../components/ui/Button";

const EXPERIENCE = [
  { role: "Senior Full-Stack Engineer", company: "TechCorp Inc.", period: "2022 – Present", desc: "Led architecture of microservices platform serving 10M+ users. Built real-time features using WebSockets and Redis.", tech: ["React", "Go", "Kubernetes", "PostgreSQL"] },
  { role: "Software Engineer", company: "StartupXYZ", period: "2020 – 2022", desc: "Joined as first engineering hire. Built product from 0 to 50K users. Led a team of 4 engineers.", tech: ["Node.js", "React", "AWS", "MongoDB"] },
  { role: "Junior Developer", company: "Digital Agency", period: "2018 – 2020", desc: "Built client websites and web apps. Developed expertise in frontend performance optimization.", tech: ["JavaScript", "PHP", "MySQL", "Docker"] },
];

const EDUCATION = [
  { degree: "B.S. Computer Science", school: "State University", period: "2014 – 2018", gpa: "3.9/4.0" },
];

export default function Resume() {
  return <div className="min-h-screen py-12 px-6">
    <SEO title="Resume" />
    <div className="max-w-3xl mx-auto">
      <div className="flex items-center justify-between mb-12">
        <div>
          <div className="flex items-center gap-3 mb-2"><span className="text-emerald-400 terminal">// </span><h1 className="text-5xl font-bold text-white">Resume</h1></div>
          <p className="text-emerald-900">{"{{SITE_NAME}}"} · {"{{EMAIL}}"}</p>
        </div>
        <Button variant="primary" size="md" className="bg-emerald-500 hover:bg-emerald-400 text-black font-bold">↓ Download PDF</Button>
      </div>
      <div className="mb-12">
        <h2 className="text-2xl font-bold text-white mb-6 flex items-center gap-2"><span className="text-emerald-400 terminal">//</span> Experience</h2>
        <div className="flex flex-col gap-6">
          {EXPERIENCE.map(exp => <div key={exp.role} className="card p-6 hover:border-emerald-500/30 transition-all">
            <div className="flex flex-wrap justify-between items-start gap-2 mb-3">
              <div><h3 className="text-white font-bold">{exp.role}</h3><p className="text-emerald-400 text-sm">{exp.company}</p></div>
              <span className="text-emerald-900 text-xs terminal bg-emerald-950 px-3 py-1 rounded">{exp.period}</span>
            </div>
            <p className="text-emerald-900 text-sm leading-relaxed mb-3">{exp.desc}</p>
            <div className="flex flex-wrap gap-2">{exp.tech.map(t => <span key={t} className="px-2 py-0.5 rounded bg-emerald-500/10 text-emerald-400 text-xs terminal">{t}</span>)}</div>
          </div>)}
        </div>
      </div>
      <div>
        <h2 className="text-2xl font-bold text-white mb-6 flex items-center gap-2"><span className="text-emerald-400 terminal">//</span> Education</h2>
        {EDUCATION.map(edu => <div key={edu.degree} className="card p-6">
          <div className="flex justify-between items-start"><div><h3 className="text-white font-bold">{edu.degree}</h3><p className="text-emerald-400 text-sm">{edu.school}</p></div><span className="text-emerald-900 text-xs terminal">{edu.period}</span></div>
          <p className="text-emerald-900 text-sm mt-2">GPA: {edu.gpa}</p>
        </div>)}
      </div>
    </div>
  </div>;
}
''',
"frontend/src/pages/Contact.tsx": '''import React, { useState } from "react";
import SEO from "../components/layout/SEO";
import Button from "../components/ui/Button";
import Input from "../components/ui/Input";
import Textarea from "../components/ui/Textarea";
import Toast from "../components/ui/Toast";

export default function Contact() {
  const [form, setForm] = useState({ name: "", email: "", subject: "", message: "" });
  const [loading, setLoading] = useState(false);
  const [toast, setToast] = useState<{ message: string; type: "success" | "error" } | null>(null);

  const submit = async (e: React.FormEvent) => {
    e.preventDefault(); setLoading(true);
    try {
      const r = await fetch("/api/v1/contact", { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify(form) });
      const d = await r.json();
      setToast({ message: d.message || "Sent!", type: r.ok ? "success" : "error" });
      if (r.ok) setForm({ name: "", email: "", subject: "", message: "" });
    } catch { setToast({ message: "Error", type: "error" }); }
    finally { setLoading(false); }
  };

  return <div className="min-h-screen py-12 px-6">
    <SEO title="Contact" />
    {toast && <Toast message={toast.message} type={toast.type} onClose={() => setToast(null)} />}
    <div className="max-w-4xl mx-auto">
      <div className="mb-12">
        <div className="flex items-center gap-3 mb-4"><span className="text-emerald-400 terminal">// </span><h1 className="text-5xl font-bold text-white">Let's <span className="text-gradient">Talk</span></h1></div>
        <p className="text-emerald-900">Open to freelance, full-time roles, and interesting collaborations.</p>
      </div>
      <div className="grid grid-cols-1 lg:grid-cols-2 gap-8">
        <div>
          <div className="card p-5 terminal text-sm mb-5">
            <p className="text-emerald-600 mb-2"><span className="text-emerald-400">$</span> cat contact.json</p>
            <p className="text-emerald-800"><span className="text-blue-400">"email"</span>: <span className="text-yellow-400">"{"{{EMAIL}}"}"</span></p>
            <p className="text-emerald-800"><span className="text-blue-400">"phone"</span>: <span className="text-yellow-400">"{"{{PHONE}}"}"</span></p>
            <p className="text-emerald-800"><span className="text-blue-400">"available"</span>: <span className="text-emerald-400">true</span></p>
            <p className="text-emerald-800"><span className="text-blue-400">"response_time"</span>: <span className="text-yellow-400">"{"< 24h"}"</span></p>
          </div>
          <div className="flex flex-col gap-3">
            {["GitHub", "LinkedIn", "Twitter"].map(s => <a key={s} href="#" className="card p-3 flex items-center gap-3 hover:border-emerald-500/30 transition-all">
              <span className="text-emerald-400 terminal text-sm">↗</span>
              <span className="text-emerald-400 terminal text-sm">{s}</span>
            </a>)}
          </div>
        </div>
        <div className="card p-6">
          <h2 className="text-xl font-bold text-white mb-5 terminal">send_message()</h2>
          <form onSubmit={submit} className="flex flex-col gap-4">
            <div className="grid grid-cols-2 gap-4">
              <Input label="Name" value={form.name} onChange={e => setForm(f => ({ ...f, name: e.target.value }))} required className="border-emerald-500/20 focus:border-emerald-500" />
              <Input label="Email" type="email" value={form.email} onChange={e => setForm(f => ({ ...f, email: e.target.value }))} required className="border-emerald-500/20 focus:border-emerald-500" />
            </div>
            <Input label="Subject" value={form.subject} onChange={e => setForm(f => ({ ...f, subject: e.target.value }))} className="border-emerald-500/20 focus:border-emerald-500" />
            <Textarea label="Message" value={form.message} onChange={e => setForm(f => ({ ...f, message: e.target.value }))} required className="border-emerald-500/20 focus:border-emerald-500" />
            <Button type="submit" loading={loading} className="bg-emerald-500 hover:bg-emerald-400 text-black font-bold">Send Message →</Button>
          </form>
        </div>
      </div>
    </div>
  </div>;
}
''',
}



# ─────────────────────────────────────────────────────────────────────────────
# TEMPLATE 4: BLOG (Editorial magazine - slate + amber)
# ─────────────────────────────────────────────────────────────────────────────

BLOG_TEMPLATE: Dict[str, str] = {
"frontend/src/index.css": '''@tailwind base;
@tailwind components;
@tailwind utilities;

@layer base {
  * { box-sizing: border-box; margin: 0; padding: 0; }
  html { scroll-behavior: smooth; }
  body { font-family: "Inter", sans-serif; -webkit-font-smoothing: antialiased; background: #0c0a09; color: #e7e5e4; }
  ::-webkit-scrollbar { width: 6px; }
  ::-webkit-scrollbar-track { background: #0c0a09; }
  ::-webkit-scrollbar-thumb { background: #78350f; border-radius: 3px; }
}

@layer components {
  .text-gradient { background: linear-gradient(135deg, #f59e0b, #fbbf24); -webkit-background-clip: text; -webkit-text-fill-color: transparent; background-clip: text; }
  .glass { background: rgba(12,10,9,0.85); backdrop-filter: blur(12px); border: 1px solid rgba(245,158,11,0.1); }
  .card { background: rgba(28,25,23,0.8); border: 1px solid rgba(245,158,11,0.08); border-radius: 0.75rem; }
  .hover-lift { transition: transform 0.3s ease, box-shadow 0.3s ease; }
  .hover-lift:hover { transform: translateY(-4px); box-shadow: 0 20px 40px rgba(245,158,11,0.08); }
  .serif { font-family: "Playfair Display", serif; }
}
''',
"frontend/src/App.tsx": '''import React from "react";
import { BrowserRouter, Routes, Route, Link, useLocation } from "react-router-dom";
import { AppProvider } from "./contexts/AppContext";
import ScrollToTop from "./components/layout/ScrollToTop";
import PageTransition from "./components/layout/PageTransition";
import Home from "./pages/Home";
import Articles from "./pages/Articles";
import ArticleDetail from "./pages/ArticleDetail";
import Categories from "./pages/Categories";
import About from "./pages/About";
import Contact from "./pages/Contact";
import { useScrollPosition } from "./hooks/useScrollPosition";
import NewsletterSection from "./components/sections/NewsletterSection";

function NavBar() {
  const [open, setOpen] = React.useState(false);
  const { isScrolled } = useScrollPosition();
  const loc = useLocation();
  const links = [{ href: "/", label: "Home" }, { href: "/articles", label: "Articles" }, { href: "/categories", label: "Categories" }, { href: "/about", label: "About" }];
  return <nav className={`fixed top-0 left-0 right-0 z-50 transition-all duration-300 ${isScrolled ? "glass shadow-sm" : "bg-transparent"}`}>
    <div className="max-w-6xl mx-auto px-6 py-4 flex items-center justify-between">
      <Link to="/" className="font-serif text-2xl font-bold"><span className="text-amber-400">{"{{SITE_NAME}}"}</span></Link>
      <div className="hidden md:flex items-center gap-7">
        {links.map(({ href, label }) => <Link key={href} to={href} className={`text-sm font-medium transition-colors ${loc.pathname === href ? "text-amber-400" : "text-stone-400 hover:text-white"}`}>{label}</Link>)}
        <Link to="/contact" className="px-5 py-2 rounded-lg border border-amber-600/40 text-amber-400 text-sm font-medium hover:bg-amber-600 hover:text-black hover:border-amber-600 transition-all">Subscribe</Link>
      </div>
      <button className="md:hidden text-stone-400 p-2" onClick={() => setOpen(!open)}>
        <svg className="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d={open ? "M6 18L18 6M6 6l12 12" : "M4 6h16M4 12h16M4 18h16"} /></svg>
      </button>
    </div>
    {open && <div className="md:hidden glass border-t border-amber-600/10 px-6 py-4 flex flex-col gap-3">
      {links.map(({ href, label }) => <Link key={href} to={href} className="text-stone-300 hover:text-white py-2" onClick={() => setOpen(false)}>{label}</Link>)}
    </div>}
  </nav>;
}

export default function App() {
  return <AppProvider>
    <BrowserRouter>
      <div className="min-h-screen bg-[#0c0a09]">
        <NavBar /><ScrollToTop />
        <main className="pt-16"><PageTransition><Routes>
          <Route path="/" element={<Home />} />
          <Route path="/articles" element={<Articles />} />
          <Route path="/articles/:id" element={<ArticleDetail />} />
          <Route path="/categories" element={<Categories />} />
          <Route path="/about" element={<About />} />
          <Route path="/contact" element={<Contact />} />
        </Routes></PageTransition></main>
        <div className="border-t border-amber-600/10"><NewsletterSection /></div>
        <footer className="border-t border-amber-600/10 py-8 px-6">
          <div className="max-w-6xl mx-auto flex flex-col md:flex-row justify-between items-center gap-4">
            <p className="font-serif text-amber-400 text-lg font-bold">{"{{SITE_NAME}}"}</p>
            <p className="text-stone-600 text-sm">© 2024 {"{{SITE_NAME}}"}. All rights reserved.</p>
          </div>
        </footer>
      </div>
    </BrowserRouter>
  </AppProvider>;
}
''',
"frontend/src/pages/Home.tsx": '''import React from "react";
import { Link } from "react-router-dom";
import SEO from "../components/layout/SEO";
import Badge from "../components/ui/Badge";
import { BlogPost } from "../types";

const POSTS: BlogPost[] = [
  { id: "1", title: "The Psychology of Great Writing: Why Stories Stick", excerpt: "Understanding the neuroscience behind narrative and how to use it to write content that resonates deeply.", content: "", author: "Alexandra Chen", authorAvatar: "https://images.unsplash.com/photo-1494790108377-be9c29b29330?w=80&q=80", date: "January 20, 2024", readTime: "9 min read", category: "Craft", image: "https://images.unsplash.com/photo-1481627834876-b7833e8f5570?w=800&q=80", tags: ["writing", "psychology"] },
  { id: "2", title: "Finding Your Voice in a World Full of Noise", excerpt: "In the age of AI-generated content, authentic human voice has never been more valuable.", content: "", author: "Marcus Wells", authorAvatar: "https://images.unsplash.com/photo-1507003211169-0a1dd7228f2d?w=80&q=80", date: "January 15, 2024", readTime: "7 min read", category: "Opinion", image: "https://images.unsplash.com/photo-1455390582262-044cdead277a?w=800&q=80", tags: ["voice", "authenticity"] },
  { id: "3", title: "The Art of the Slow Essay: Embracing Depth", excerpt: "Why longform writing still matters, and how to craft essays that reward careful reading.", content: "", author: "Sarah Kim", authorAvatar: "https://images.unsplash.com/photo-1438761681033-6461ffad8d80?w=80&q=80", date: "January 10, 2024", readTime: "12 min read", category: "Essays", image: "https://images.unsplash.com/photo-1457369804613-52c61a468e7d?w=800&q=80", tags: ["essays", "longform"] },
  { id: "4", title: "Notes on Minimalism and Prose", excerpt: "Hemingway said it best: write clearly, think straight. Lessons from the masters of spare prose.", content: "", author: "Alexandra Chen", authorAvatar: "https://images.unsplash.com/photo-1494790108377-be9c29b29330?w=80&q=80", date: "January 5, 2024", readTime: "5 min read", category: "Craft", image: "https://images.unsplash.com/photo-1495446815901-a7297e633e8d?w=800&q=80", tags: ["minimalism", "style"] },
];

export default function Home() {
  const [featured, ...rest] = POSTS;
  return <div>
    <SEO title="Home" description="{{TAGLINE}}" />
    <section className="py-20 px-6 border-b border-amber-600/10">
      <div className="max-w-4xl mx-auto text-center">
        <p className="text-amber-400 text-sm tracking-[0.3em] uppercase mb-4">Est. 2020</p>
        <h1 className="font-serif text-6xl md:text-8xl font-bold text-white mb-6">{"{{SITE_NAME}}"}</h1>
        <p className="text-stone-400 text-xl max-w-2xl mx-auto leading-relaxed">{"{{TAGLINE}}"}</p>
      </div>
    </section>
    <section className="py-16 px-6">
      <div className="max-w-6xl mx-auto">
        <div className="grid grid-cols-1 lg:grid-cols-3 gap-8">
          <div className="lg:col-span-2">
            <h2 className="font-serif text-2xl text-stone-400 mb-6 border-b border-amber-600/20 pb-3">Featured Story</h2>
            <article className="group cursor-pointer">
              <div className="overflow-hidden rounded-xl h-72 mb-6">
                <img src={featured.image} alt={featured.title} className="w-full h-full object-cover transition-transform duration-700 group-hover:scale-105" />
              </div>
              <Badge variant="warning" className="mb-3">{featured.category}</Badge>
              <h3 className="font-serif text-4xl font-bold text-white leading-tight mb-4 group-hover:text-amber-400 transition-colors">{featured.title}</h3>
              <p className="text-stone-500 leading-relaxed mb-5">{featured.excerpt}</p>
              <div className="flex items-center gap-3">
                <img src={featured.authorAvatar} alt={featured.author} className="w-9 h-9 rounded-full object-cover" />
                <div>
                  <p className="text-white text-sm font-medium">{featured.author}</p>
                  <p className="text-stone-600 text-xs">{featured.date} · {featured.readTime}</p>
                </div>
              </div>
            </article>
          </div>
          <div>
            <h2 className="font-serif text-2xl text-stone-400 mb-6 border-b border-amber-600/20 pb-3">Recent Posts</h2>
            <div className="flex flex-col gap-6">
              {rest.map(post => <article key={post.id} className="group cursor-pointer flex gap-4">
                <div className="w-20 h-20 rounded-lg overflow-hidden flex-shrink-0">
                  <img src={post.image} alt={post.title} className="w-full h-full object-cover group-hover:scale-105 transition-transform duration-500" />
                </div>
                <div className="flex-1">
                  <Badge variant="warning" size="sm" className="mb-1">{post.category}</Badge>
                  <h3 className="text-white text-sm font-semibold leading-snug group-hover:text-amber-400 transition-colors mb-1">{post.title}</h3>
                  <p className="text-stone-600 text-xs">{post.readTime}</p>
                </div>
              </article>)}
            </div>
            <Link to="/articles" className="block mt-6 text-amber-400 text-sm hover:text-amber-300 transition-colors">View all articles →</Link>
          </div>
        </div>
      </div>
    </section>
  </div>;
}
''',
"frontend/src/pages/Articles.tsx": '''import React, { useState } from "react";
import SEO from "../components/layout/SEO";
import Badge from "../components/ui/Badge";
import { BlogPost } from "../types";

const POSTS: BlogPost[] = [
  { id: "1", title: "The Psychology of Great Writing: Why Stories Stick", excerpt: "Understanding the neuroscience behind narrative and how to write content that resonates deeply.", content: "", author: "Alexandra Chen", authorAvatar: "https://images.unsplash.com/photo-1494790108377-be9c29b29330?w=80&q=80", date: "Jan 20, 2024", readTime: "9 min read", category: "Craft", image: "https://images.unsplash.com/photo-1481627834876-b7833e8f5570?w=600&q=80", tags: ["writing"] },
  { id: "2", title: "Finding Your Voice in a World Full of Noise", excerpt: "In the age of AI, authentic human voice has never been more valuable.", content: "", author: "Marcus Wells", authorAvatar: "https://images.unsplash.com/photo-1507003211169-0a1dd7228f2d?w=80&q=80", date: "Jan 15, 2024", readTime: "7 min read", category: "Opinion", image: "https://images.unsplash.com/photo-1455390582262-044cdead277a?w=600&q=80", tags: ["voice"] },
  { id: "3", title: "The Art of the Slow Essay: Embracing Depth", excerpt: "Why longform writing still matters in the age of short attention spans.", content: "", author: "Sarah Kim", authorAvatar: "https://images.unsplash.com/photo-1438761681033-6461ffad8d80?w=80&q=80", date: "Jan 10, 2024", readTime: "12 min read", category: "Essays", image: "https://images.unsplash.com/photo-1457369804613-52c61a468e7d?w=600&q=80", tags: ["essays"] },
  { id: "4", title: "Notes on Minimalism and Prose", excerpt: "Lessons from the masters of spare, clear prose.", content: "", author: "Alexandra Chen", authorAvatar: "https://images.unsplash.com/photo-1494790108377-be9c29b29330?w=80&q=80", date: "Jan 5, 2024", readTime: "5 min read", category: "Craft", image: "https://images.unsplash.com/photo-1495446815901-a7297e633e8d?w=600&q=80", tags: ["style"] },
  { id: "5", title: "On Reading Widely and Writing Deeply", excerpt: "The unexpected ways reading across genres makes you a better writer.", content: "", author: "James Park", authorAvatar: "https://images.unsplash.com/photo-1535713875002-d1d0cf377fde?w=80&q=80", date: "Dec 28, 2023", readTime: "8 min read", category: "Craft", image: "https://images.unsplash.com/photo-1481627834876-b7833e8f5570?w=600&q=80", tags: ["reading"] },
];

const CATS = ["All", "Craft", "Opinion", "Essays"];

export default function Articles() {
  const [cat, setCat] = useState("All");
  const filtered = POSTS.filter(p => cat === "All" || p.category === cat);
  return <div className="min-h-screen py-12 px-6">
    <SEO title="Articles" />
    <div className="max-w-4xl mx-auto">
      <h1 className="font-serif text-5xl font-bold text-white mb-3">All <span className="text-gradient">Articles</span></h1>
      <p className="text-stone-500 mb-8">Essays, reflections, and craft notes.</p>
      <div className="flex flex-wrap gap-2 mb-10">
        {CATS.map(c => <button key={c} onClick={() => setCat(c)} className={`px-4 py-1.5 rounded-full text-sm font-medium border transition-all ${cat === c ? "bg-amber-600 border-amber-600 text-black" : "border-amber-600/20 text-stone-400 hover:border-amber-600/50 hover:text-amber-400"}`}>{c}</button>)}
      </div>
      <div className="flex flex-col gap-8">
        {filtered.map(post => <article key={post.id} className="group border-b border-amber-600/10 pb-8 grid md:grid-cols-4 gap-6">
          <div className="md:col-span-1 h-32 rounded-xl overflow-hidden">
            <img src={post.image} alt={post.title} className="w-full h-full object-cover group-hover:scale-105 transition-transform duration-500" />
          </div>
          <div className="md:col-span-3">
            <div className="flex items-center gap-3 mb-2"><Badge variant="warning" size="sm">{post.category}</Badge><span className="text-stone-600 text-xs">{post.readTime}</span></div>
            <h2 className="font-serif text-2xl font-bold text-white mb-2 group-hover:text-amber-400 transition-colors cursor-pointer">{post.title}</h2>
            <p className="text-stone-500 text-sm leading-relaxed mb-4">{post.excerpt}</p>
            <div className="flex items-center gap-2">
              <img src={post.authorAvatar} alt={post.author} className="w-7 h-7 rounded-full object-cover" />
              <span className="text-stone-400 text-xs">{post.author} · {post.date}</span>
            </div>
          </div>
        </article>)}
      </div>
    </div>
  </div>;
}
''',
"frontend/src/pages/ArticleDetail.tsx": '''import React from "react";
import { useParams, Link } from "react-router-dom";
import SEO from "../components/layout/SEO";
import Badge from "../components/ui/Badge";

const SAMPLE = { id: "1", title: "The Psychology of Great Writing: Why Stories Stick", excerpt: "Understanding the neuroscience behind narrative.", content: `<p>Great writing isn't just about grammar or vocabulary. It's about understanding how the human brain processes information — and using that understanding to craft content that resonates.</p><h2>The Narrative Brain</h2><p>Humans are wired for stories. Neuroscientists have found that when we listen to or read a story, our brains light up in the same regions as if we were experiencing the events ourselves. This phenomenon, called "neural coupling," is the secret weapon of great writers.</p><h2>The Emotional Core</h2><p>Every piece of writing that has ever moved someone has an emotional core. Before you write a single word, ask yourself: what do I want my reader to feel? Not think — feel.</p><p>When you lead with emotion and follow with reason, you create writing that is both compelling and persuasive. This is the psychology of great writing distilled to its essence.</p>`, author: "Alexandra Chen", authorAvatar: "https://images.unsplash.com/photo-1494790108377-be9c29b29330?w=80&q=80", date: "January 20, 2024", readTime: "9 min read", category: "Craft", image: "https://images.unsplash.com/photo-1481627834876-b7833e8f5570?w=1200&q=80", tags: ["writing", "psychology"] };

export default function ArticleDetail() {
  const { id } = useParams();
  const post = SAMPLE;
  return <div className="min-h-screen py-12 px-6">
    <SEO title={post.title} description={post.excerpt} />
    <div className="max-w-3xl mx-auto">
      <div className="flex items-center gap-2 text-sm text-stone-600 mb-8">
        <Link to="/" className="hover:text-white">Home</Link> <span>/</span>
        <Link to="/articles" className="hover:text-white">Articles</Link> <span>/</span>
        <span className="text-stone-400 truncate">{post.title}</span>
      </div>
      <Badge variant="warning" className="mb-4">{post.category}</Badge>
      <h1 className="font-serif text-4xl md:text-5xl font-bold text-white leading-tight mb-6">{post.title}</h1>
      <div className="flex items-center gap-4 mb-8 pb-6 border-b border-amber-600/10">
        <img src={post.authorAvatar} alt={post.author} className="w-12 h-12 rounded-full object-cover ring-2 ring-amber-600/20" />
        <div><p className="text-white font-semibold">{post.author}</p><p className="text-stone-600 text-sm">{post.date} · {post.readTime}</p></div>
      </div>
      <div className="h-72 rounded-2xl overflow-hidden mb-10">
        <img src={post.image} alt={post.title} className="w-full h-full object-cover" />
      </div>
      <div className="prose max-w-none text-stone-300 leading-relaxed [&_h2]:font-serif [&_h2]:text-2xl [&_h2]:font-bold [&_h2]:text-white [&_h2]:mt-8 [&_h2]:mb-4 [&_p]:mb-4 [&_p]:text-stone-400 [&_p]:leading-relaxed" dangerouslySetInnerHTML={{ __html: post.content }} />
    </div>
  </div>;
}
''',
"frontend/src/pages/Categories.tsx": '''import React from "react";
import SEO from "../components/layout/SEO";

const CATS = [
  { name: "Craft", desc: "The art and craft of writing — technique, style, and process.", count: 24, icon: "✍️" },
  { name: "Opinion", desc: "Perspectives on culture, technology, and ideas that matter.", count: 18, icon: "💭" },
  { name: "Essays", desc: "Long-form explorations of complex topics.", count: 12, icon: "📖" },
  { name: "Interviews", desc: "Conversations with writers, thinkers, and creators.", count: 9, icon: "🎙" },
  { name: "Reviews", desc: "Honest reviews of books, tools, and resources.", count: 15, icon: "⭐" },
  { name: "Notes", desc: "Short observations, links, and miscellany.", count: 31, icon: "📝" },
];

export default function Categories() {
  return <div className="min-h-screen py-12 px-6">
    <SEO title="Categories" />
    <div className="max-w-4xl mx-auto">
      <h1 className="font-serif text-5xl font-bold text-white mb-3">Explore <span className="text-gradient">Topics</span></h1>
      <p className="text-stone-500 mb-12">Browse articles by category.</p>
      <div className="grid grid-cols-1 md:grid-cols-2 gap-5">
        {CATS.map(cat => <div key={cat.name} className="card p-6 hover-lift hover:border-amber-600/20 transition-all group cursor-pointer">
          <div className="flex items-start justify-between mb-3">
            <span className="text-3xl">{cat.icon}</span>
            <span className="text-stone-600 text-sm">{cat.count} articles</span>
          </div>
          <h3 className="font-serif text-xl font-bold text-white mb-2 group-hover:text-amber-400 transition-colors">{cat.name}</h3>
          <p className="text-stone-500 text-sm">{cat.desc}</p>
        </div>)}
      </div>
    </div>
  </div>;
}
''',
"frontend/src/pages/About.tsx": '''import React from "react";
import SEO from "../components/layout/SEO";

export default function About() {
  return <div className="min-h-screen py-12 px-6">
    <SEO title="About" />
    <div className="max-w-3xl mx-auto">
      <h1 className="font-serif text-5xl font-bold text-white mb-8">About <span className="text-gradient">{"{{SITE_NAME}}"}</span></h1>
      <div className="h-72 rounded-2xl overflow-hidden mb-10">
        <img src="https://images.unsplash.com/photo-1455390582262-044cdead277a?w=1200&q=80" alt="Writing" className="w-full h-full object-cover" />
      </div>
      <div className="prose max-w-none">
        <p className="text-stone-400 text-lg leading-relaxed mb-6">{"{{DESCRIPTION}}"}</p>
        <p className="text-stone-500 leading-relaxed mb-6">{"{{SITE_NAME}}"} is a publication dedicated to the craft of writing and the power of ideas. We publish essays, interviews, and criticism that take both writing and thinking seriously.</p>
        <p className="text-stone-500 leading-relaxed mb-8">Founded in 2020, we believe that in a world of noise, the most valuable thing you can offer is genuine thought, carefully expressed.</p>
        <div className="grid grid-cols-3 gap-4 mb-8">
          {[["120+", "Articles"], ["4K+", "Readers"], ["3", "Years"], ].map(([num, label]) => <div key={label} className="card p-4 text-center"><p className="font-serif text-3xl font-bold text-amber-400 mb-1">{num}</p><p className="text-stone-500 text-sm">{label}</p></div>)}
        </div>
        <div className="card p-6">
          <h3 className="font-serif text-xl font-bold text-white mb-3">Get in touch</h3>
          <p className="text-stone-500 text-sm mb-2">📧 {"{{EMAIL}}"}</p>
          <p className="text-stone-500 text-sm">📞 {"{{PHONE}}"}</p>
        </div>
      </div>
    </div>
  </div>;
}
''',
"frontend/src/pages/Contact.tsx": '''import React, { useState } from "react";
import SEO from "../components/layout/SEO";
import Button from "../components/ui/Button";
import Input from "../components/ui/Input";
import Textarea from "../components/ui/Textarea";
import Toast from "../components/ui/Toast";

export default function Contact() {
  const [form, setForm] = useState({ name: "", email: "", subject: "", message: "" });
  const [loading, setLoading] = useState(false);
  const [toast, setToast] = useState<{ message: string; type: "success" | "error" } | null>(null);

  const submit = async (e: React.FormEvent) => {
    e.preventDefault(); setLoading(true);
    try {
      const r = await fetch("/api/v1/contact", { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify(form) });
      const d = await r.json();
      setToast({ message: d.message || "Sent!", type: r.ok ? "success" : "error" });
      if (r.ok) setForm({ name: "", email: "", subject: "", message: "" });
    } catch { setToast({ message: "Error", type: "error" }); }
    finally { setLoading(false); }
  };

  return <div className="min-h-screen py-12 px-6">
    <SEO title="Contact" />
    {toast && <Toast message={toast.message} type={toast.type} onClose={() => setToast(null)} />}
    <div className="max-w-2xl mx-auto">
      <h1 className="font-serif text-5xl font-bold text-white mb-3">Get in <span className="text-gradient">Touch</span></h1>
      <p className="text-stone-500 mb-10">Pitches, feedback, collaboration requests — always welcome.</p>
      <div className="card p-8">
        <form onSubmit={submit} className="flex flex-col gap-5">
          <div className="grid grid-cols-2 gap-5">
            <Input label="Name" value={form.name} onChange={e => setForm(f => ({ ...f, name: e.target.value }))} required />
            <Input label="Email" type="email" value={form.email} onChange={e => setForm(f => ({ ...f, email: e.target.value }))} required />
          </div>
          <Input label="Subject" value={form.subject} onChange={e => setForm(f => ({ ...f, subject: e.target.value }))} />
          <Textarea label="Message" value={form.message} onChange={e => setForm(f => ({ ...f, message: e.target.value }))} required rows={6} />
          <Button type="submit" loading={loading} className="bg-amber-600 hover:bg-amber-500 text-black font-semibold">Send Message →</Button>
        </form>
      </div>
    </div>
  </div>;
}
''',
}


# ─────────────────────────────────────────────────────────────────────────────
# TEMPLATE 5: RESTAURANT (Rich black + gold, fine dining)
# ─────────────────────────────────────────────────────────────────────────────

RESTAURANT_TEMPLATE: Dict[str, str] = {
"frontend/src/index.css": '''@tailwind base;
@tailwind components;
@tailwind utilities;

@layer base {
  * { box-sizing: border-box; margin: 0; padding: 0; }
  html { scroll-behavior: smooth; }
  body { font-family: "Inter", sans-serif; -webkit-font-smoothing: antialiased; background: #050505; color: #e8e6e1; }
  ::-webkit-scrollbar { width: 6px; }
  ::-webkit-scrollbar-track { background: #050505; }
  ::-webkit-scrollbar-thumb { background: #92400e; border-radius: 3px; }
}

@layer components {
  .text-gradient { background: linear-gradient(135deg, #f59e0b, #d97706); -webkit-background-clip: text; -webkit-text-fill-color: transparent; background-clip: text; }
  .glass { background: rgba(5,5,5,0.85); backdrop-filter: blur(12px); border: 1px solid rgba(245,158,11,0.1); }
  .card { background: rgba(10,8,5,0.9); border: 1px solid rgba(245,158,11,0.08); border-radius: 1rem; }
  .hover-lift { transition: transform 0.3s ease, box-shadow 0.3s ease; }
  .hover-lift:hover { transform: translateY(-4px); box-shadow: 0 20px 60px rgba(245,158,11,0.1); }
  .serif { font-family: "Playfair Display", serif; }
}
''',
"frontend/src/App.tsx": '''import React from "react";
import { BrowserRouter, Routes, Route, Link, useLocation } from "react-router-dom";
import { AppProvider } from "./contexts/AppContext";
import ScrollToTop from "./components/layout/ScrollToTop";
import PageTransition from "./components/layout/PageTransition";
import Home from "./pages/Home";
import Menu from "./pages/Menu";
import Reservations from "./pages/Reservations";
import About from "./pages/About";
import Gallery from "./pages/Gallery";
import Contact from "./pages/Contact";
import { useScrollPosition } from "./hooks/useScrollPosition";

function NavBar() {
  const [open, setOpen] = React.useState(false);
  const { isScrolled } = useScrollPosition();
  const loc = useLocation();
  const links = [{ href: "/", label: "Home" }, { href: "/menu", label: "Menu" }, { href: "/about", label: "Our Story" }, { href: "/gallery", label: "Gallery" }, { href: "/contact", label: "Contact" }];
  return <nav className={`fixed top-0 left-0 right-0 z-50 transition-all duration-500 ${isScrolled ? "glass" : "bg-transparent"}`}>
    <div className="max-w-7xl mx-auto px-8 py-5 flex items-center justify-between">
      <Link to="/" className="font-serif text-2xl font-bold text-yellow-400 tracking-wider">{"{{SITE_NAME}}"}</Link>
      <div className="hidden md:flex items-center gap-8">
        {links.map(({ href, label }) => <Link key={href} to={href} className={`text-sm tracking-widest uppercase transition-colors ${loc.pathname === href ? "text-yellow-400" : "text-gray-400 hover:text-white"}`}>{label}</Link>)}
        <Link to="/reservations" className="px-6 py-2.5 border border-yellow-600 text-yellow-400 text-sm tracking-widest uppercase hover:bg-yellow-600 hover:text-black transition-all">Reserve</Link>
      </div>
      <button className="md:hidden text-yellow-400 p-2" onClick={() => setOpen(!open)}>
        <svg className="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path strokeLinecap="round" strokeLinejoin="round" strokeWidth={1.5} d={open ? "M6 18L18 6M6 6l12 12" : "M4 6h16M4 12h16M4 18h16"} /></svg>
      </button>
    </div>
    {open && <div className="md:hidden glass border-t border-yellow-600/10 px-8 py-6 flex flex-col gap-5">
      {links.map(({ href, label }) => <Link key={href} to={href} className="text-gray-300 hover:text-white tracking-widest uppercase text-sm" onClick={() => setOpen(false)}>{label}</Link>)}
      <Link to="/reservations" className="text-yellow-400 tracking-widest uppercase text-sm" onClick={() => setOpen(false)}>Reserve a Table</Link>
    </div>}
  </nav>;
}

export default function App() {
  return <AppProvider>
    <BrowserRouter>
      <div className="min-h-screen bg-[#050505]">
        <NavBar /><ScrollToTop />
        <main><PageTransition><Routes>
          <Route path="/" element={<Home />} />
          <Route path="/menu" element={<Menu />} />
          <Route path="/reservations" element={<Reservations />} />
          <Route path="/about" element={<About />} />
          <Route path="/gallery" element={<Gallery />} />
          <Route path="/contact" element={<Contact />} />
        </Routes></PageTransition></main>
        <footer className="border-t border-yellow-600/10 py-16 px-8">
          <div className="max-w-7xl mx-auto text-center">
            <p className="font-serif text-yellow-400 text-3xl font-bold mb-2">{"{{SITE_NAME}}"}</p>
            <p className="text-yellow-700 text-xs tracking-[0.4em] uppercase mb-8">Fine Dining Experience</p>
            <div className="flex justify-center flex-wrap gap-8 text-gray-600 text-sm mb-8">
              <span>{"{{EMAIL}}"}</span><span>{"{{PHONE}}"}</span><span>{"{{ADDRESS}}"}</span>
            </div>
            <p className="text-gray-800 text-xs">© 2024 {"{{SITE_NAME}}"}. All rights reserved.</p>
          </div>
        </footer>
      </div>
    </BrowserRouter>
  </AppProvider>;
}
''',
"frontend/src/pages/Home.tsx": '''import React from "react";
import { Link } from "react-router-dom";
import SEO from "../components/layout/SEO";

const HIGHLIGHTS = [
  { label: "Michelin Stars", val: "3" },
  { label: "Years of Excellence", val: "15+" },
  { label: "Happy Guests", val: "50K+" },
  { label: "Wines Curated", val: "120+" },
];

const FEATURES = [
  {
    icon: (
      <svg className="w-7 h-7" fill="none" stroke="currentColor" viewBox="0 0 24 24">
        <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={1.2} d="M12 3v1m0 16v1m9-9h-1M4 12H3m15.364-6.364l-.707.707M6.343 17.657l-.707.707M17.657 17.657l-.707-.707M6.343 6.343l-.707-.707M12 7a5 5 0 100 10A5 5 0 0012 7z" />
      </svg>
    ),
    title: "Farm to Table",
    desc: "Ingredients sourced fresh daily from local artisan farmers and trusted global suppliers.",
  },
  {
    icon: (
      <svg className="w-7 h-7" fill="none" stroke="currentColor" viewBox="0 0 24 24">
        <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={1.2} d="M9 12l2 2 4-4m5.618-4.016A11.955 11.955 0 0112 2.944a11.955 11.955 0 01-8.618 3.04A12.02 12.02 0 003 9c0 5.591 3.824 10.29 9 11.622 5.176-1.332 9-6.03 9-11.622 0-1.042-.133-2.052-.382-3.016z" />
      </svg>
    ),
    title: "Award Winning",
    desc: "Three Michelin stars and numerous culinary accolades celebrating our pursuit of perfection.",
  },
  {
    icon: (
      <svg className="w-7 h-7" fill="none" stroke="currentColor" viewBox="0 0 24 24">
        <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={1.2} d="M17 20h5v-2a3 3 0 00-5.356-1.857M17 20H7m10 0v-2c0-.656-.126-1.283-.356-1.857M7 20H2v-2a3 3 0 015.356-1.857M7 20v-2c0-.656.126-1.283.356-1.857m0 0a5.002 5.002 0 019.288 0M15 7a3 3 0 11-6 0 3 3 0 016 0z" />
      </svg>
    ),
    title: "Intimate Dining",
    desc: "Only 12 tables ensure every guest receives the undivided attention they deserve.",
  },
];

const SIGNATURES = [
  {
    img: "https://images.unsplash.com/photo-1544025162-d76694265947?w=800&q=80",
    name: "Wagyu Tenderloin",
    desc: "A5 grade with truffle jus & pomme purée",
    price: "$185",
  },
  {
    img: "https://images.unsplash.com/photo-1559339352-11d035aa65de?w=800&q=80",
    name: "Butter Poached Lobster",
    desc: "Champagne beurre blanc & caviar garnish",
    price: "$145",
  },
  {
    img: "https://images.unsplash.com/photo-1565958011703-44f9829ba187?w=800&q=80",
    name: "Valrhona Chocolate Sphere",
    desc: "Warm caramel pour & praline ice cream",
    price: "$32",
  },
];

const TESTIMONIALS = [
  {
    quote: "An extraordinary journey of flavour. {{SITE_NAME}} redefines what fine dining can be.",
    author: "— The New York Times",
  },
  {
    quote: "Every dish tells a story. This is the most memorable meal of my life.",
    author: "— Michelin Guide",
  },
  {
    quote: "Impeccable. The service, the atmosphere, the food — all flawless.",
    author: "— Food & Wine Magazine",
  },
];

export default function Home() {
  return (
    <div className="min-h-screen">
      <SEO title="{{SITE_NAME}} — Fine Dining" />

      {/* Hero */}
      <section className="relative h-screen flex items-center justify-center overflow-hidden">
        <img
          src="https://images.unsplash.com/photo-1414235077428-338989a2e8c0?w=2000&q=80"
          alt="{{SITE_NAME}} dining room"
          className="absolute inset-0 w-full h-full object-cover opacity-25"
        />
        <div className="absolute inset-0 bg-gradient-to-b from-black/60 via-transparent to-black" />
        <div className="relative z-10 text-center px-8 max-w-4xl mx-auto">
          <div className="flex items-center justify-center gap-3 mb-6">
            <span className="w-12 h-px bg-yellow-600" />
            <p className="text-yellow-500 text-xs tracking-[0.4em] uppercase">Est. 2009 · New York</p>
            <span className="w-12 h-px bg-yellow-600" />
          </div>
          <h1 className="font-serif text-6xl md:text-8xl font-bold text-white mb-6 leading-none">
            <span className="text-yellow-400">{{SITE_NAME}}</span>
          </h1>
          <p className="text-gray-400 text-lg md:text-xl font-serif italic mb-10 leading-relaxed">
            {{TAGLINE}}
          </p>
          <div className="flex flex-col sm:flex-row gap-4 justify-center">
            <Link
              to="/reservations"
              className="px-10 py-4 bg-yellow-600 text-black text-sm tracking-widest uppercase font-semibold hover:bg-yellow-500 transition-all"
            >
              Reserve a Table
            </Link>
            <Link
              to="/menu"
              className="px-10 py-4 border border-yellow-600/50 text-yellow-400 text-sm tracking-widest uppercase hover:border-yellow-600 hover:bg-yellow-600/10 transition-all"
            >
              View Menu
            </Link>
          </div>
        </div>
        <div className="absolute bottom-10 left-1/2 -translate-x-1/2 animate-bounce">
          <svg className="w-5 h-5 text-yellow-600" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={1.5} d="M19 9l-7 7-7-7" />
          </svg>
        </div>
      </section>

      {/* Stats */}
      <section className="border-y border-yellow-600/10 py-12 px-8">
        <div className="max-w-5xl mx-auto grid grid-cols-2 md:grid-cols-4 gap-8">
          {HIGHLIGHTS.map(({ label, val }) => (
            <div key={label} className="text-center">
              <p className="font-serif text-4xl font-bold text-yellow-400 mb-1">{val}</p>
              <p className="text-gray-600 text-xs uppercase tracking-widest">{label}</p>
            </div>
          ))}
        </div>
      </section>

      {/* Features */}
      <section className="py-24 px-8">
        <div className="max-w-6xl mx-auto">
          <div className="text-center mb-16">
            <div className="flex items-center justify-center gap-3 mb-4">
              <span className="w-12 h-px bg-yellow-600" />
              <p className="text-yellow-500 text-xs tracking-[0.3em] uppercase">Why {{SITE_NAME}}</p>
              <span className="w-12 h-px bg-yellow-600" />
            </div>
            <h2 className="font-serif text-5xl font-bold text-white">
              A Philosophy of <span className="text-yellow-400">Perfection</span>
            </h2>
          </div>
          <div className="grid grid-cols-1 md:grid-cols-3 gap-8">
            {FEATURES.map((f) => (
              <div key={f.title} className="border border-yellow-600/10 p-8 hover:border-yellow-600/30 transition-all group">
                <div className="text-yellow-500 mb-5 group-hover:text-yellow-400 transition-colors">{f.icon}</div>
                <h3 className="font-serif text-xl font-bold text-white mb-3">{f.title}</h3>
                <p className="text-gray-500 text-sm leading-relaxed">{f.desc}</p>
              </div>
            ))}
          </div>
        </div>
      </section>

      {/* About snippet */}
      <section className="py-24 px-8 border-t border-yellow-600/10">
        <div className="max-w-6xl mx-auto grid grid-cols-1 lg:grid-cols-2 gap-16 items-center">
          <div className="relative">
            <img
              src="https://images.unsplash.com/photo-1424847651672-bf20a4b0982b?w=900&q=80"
              alt="Chef at work"
              className="w-full h-[480px] object-cover opacity-70"
            />
            <div className="absolute -bottom-6 -right-6 border border-yellow-600/30 p-6 bg-black hidden md:block">
              <p className="font-serif text-yellow-400 text-3xl font-bold">15+</p>
              <p className="text-gray-600 text-xs uppercase tracking-wider">Years of Craft</p>
            </div>
          </div>
          <div>
            <div className="flex items-center gap-3 mb-6">
              <span className="w-12 h-px bg-yellow-600" />
              <p className="text-yellow-500 text-xs tracking-[0.3em] uppercase">Our Story</p>
            </div>
            <h2 className="font-serif text-4xl font-bold text-white mb-6 leading-tight">
              Born from a Passion<br />for <span className="text-yellow-400">Excellence</span>
            </h2>
            <p className="text-gray-500 leading-relaxed mb-4">
              {{SITE_NAME}} was founded on the belief that a truly great meal transcends sustenance — it becomes a memory. Our chef returned from two decades abroad with a singular vision: to create a dining experience unlike any other.
            </p>
            <p className="text-gray-600 leading-relaxed mb-8 text-sm">
              Every element — from the hand-painted ceramics to the hand-selected wines — is chosen with obsessive care. We exist to make your evening extraordinary.
            </p>
            <Link
              to="/about"
              className="inline-flex items-center gap-2 text-yellow-400 text-sm tracking-widest uppercase border-b border-yellow-600/30 pb-1 hover:border-yellow-400 transition-colors"
            >
              Discover Our Story
              <svg className="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={1.5} d="M17 8l4 4m0 0l-4 4m4-4H3" />
              </svg>
            </Link>
          </div>
        </div>
      </section>

      {/* Signature Dishes */}
      <section className="py-24 px-8 border-t border-yellow-600/10">
        <div className="max-w-6xl mx-auto">
          <div className="text-center mb-16">
            <div className="flex items-center justify-center gap-3 mb-4">
              <span className="w-12 h-px bg-yellow-600" />
              <p className="text-yellow-500 text-xs tracking-[0.3em] uppercase">Chef\'s Selection</p>
              <span className="w-12 h-px bg-yellow-600" />
            </div>
            <h2 className="font-serif text-5xl font-bold text-white">
              Signature <span className="text-yellow-400">Creations</span>
            </h2>
          </div>
          <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
            {SIGNATURES.map((dish) => (
              <div key={dish.name} className="group cursor-pointer">
                <div className="overflow-hidden mb-4 h-64">
                  <img
                    src={dish.img}
                    alt={dish.name}
                    className="w-full h-full object-cover opacity-75 group-hover:opacity-90 group-hover:scale-105 transition-all duration-500"
                  />
                </div>
                <div className="flex items-start justify-between">
                  <div>
                    <h3 className="font-serif text-white text-lg font-bold group-hover:text-yellow-400 transition-colors">
                      {dish.name}
                    </h3>
                    <p className="text-gray-600 text-xs mt-1 italic">{dish.desc}</p>
                  </div>
                  <span className="text-yellow-400 font-bold ml-4 flex-shrink-0">{dish.price}</span>
                </div>
              </div>
            ))}
          </div>
          <div className="text-center mt-12">
            <Link
              to="/menu"
              className="px-10 py-4 border border-yellow-600/40 text-yellow-400 text-sm tracking-widest uppercase hover:border-yellow-600 hover:bg-yellow-600/10 transition-all inline-block"
            >
              View Full Menu
            </Link>
          </div>
        </div>
      </section>

      {/* Testimonials */}
      <section className="py-24 px-8 border-t border-yellow-600/10 bg-gradient-to-b from-transparent to-yellow-950/5">
        <div className="max-w-5xl mx-auto">
          <div className="text-center mb-16">
            <div className="flex items-center justify-center gap-3 mb-4">
              <span className="w-12 h-px bg-yellow-600" />
              <p className="text-yellow-500 text-xs tracking-[0.3em] uppercase">Press & Praise</p>
              <span className="w-12 h-px bg-yellow-600" />
            </div>
            <h2 className="font-serif text-5xl font-bold text-white">
              What They\'re <span className="text-yellow-400">Saying</span>
            </h2>
          </div>
          <div className="grid grid-cols-1 md:grid-cols-3 gap-8">
            {TESTIMONIALS.map((t) => (
              <div key={t.author} className="border border-yellow-600/10 p-8 text-center">
                <p className="text-yellow-600 text-3xl font-serif mb-4">"</p>
                <p className="text-gray-400 font-serif italic leading-relaxed mb-6 text-sm">{t.quote}</p>
                <p className="text-yellow-700 text-xs tracking-widest uppercase">{t.author}</p>
              </div>
            ))}
          </div>
        </div>
      </section>

      {/* CTA */}
      <section className="py-24 px-8 border-t border-yellow-600/10 text-center">
        <div className="max-w-2xl mx-auto">
          <div className="flex items-center justify-center gap-3 mb-6">
            <span className="w-12 h-px bg-yellow-600" />
            <p className="text-yellow-500 text-xs tracking-[0.3em] uppercase">Reserve Your Evening</p>
            <span className="w-12 h-px bg-yellow-600" />
          </div>
          <h2 className="font-serif text-5xl font-bold text-white mb-4">
            An Evening You\'ll <span className="text-yellow-400">Never Forget</span>
          </h2>
          <p className="text-gray-500 font-serif italic mb-10">
            Tables are limited. We recommend reserving at least two weeks in advance.
          </p>
          <Link
            to="/reservations"
            className="px-14 py-5 bg-yellow-600 text-black text-sm tracking-widest uppercase font-semibold hover:bg-yellow-500 transition-all inline-block"
          >
            Make a Reservation
          </Link>
        </div>
      </section>
    </div>
  );
}
''',
"frontend/src/pages/Menu.tsx": '''import React, { useState } from "react";
import SEO from "../components/layout/SEO";

const MENU = {
  "Starters": [
    { name: "Oysters Rockefeller", desc: "Six fresh oysters, spinach, hollandaise, crispy pancetta", price: "$45" },
    { name: "Foie Gras Terrine", desc: "Brioche toast, fig compote, port wine jelly", price: "$58" },
    { name: "Burrata Caprese", desc: "Buffalo burrata, heritage tomatoes, basil oil, aged balsamic", price: "$38" },
    { name: "Yellowfin Tuna Tartare", desc: "Avocado, ponzu, crispy wonton, sesame", price: "$42" },
  ],
  "Mains": [
    { name: "Seared Wagyu Tenderloin", desc: "A5 grade, truffle jus, pomme purée, micro herbs", price: "$185" },
    { name: "Butter Poached Lobster", desc: "Maine lobster, champagne beurre blanc, caviar garnish", price: "$145" },
    { name: "Pan Seared Duck Breast", desc: "Cherry gastrique, wild mushroom risotto, crispy leg confit", price: "$78" },
    { name: "Chilean Sea Bass", desc: "Miso glaze, bok choy, sake beurre blanc, crispy rice", price: "$92" },
  ],
  "Desserts": [
    { name: "Valrhona Chocolate Sphere", desc: "Warm caramel pour, praline ice cream, gold flake", price: "$32" },
    { name: "Crème Brûlée", desc: "Classic vanilla, seasonal berries, candied lemon", price: "$24" },
    { name: "Artisan Cheese Selection", desc: "Honeycomb, walnut bread, seasonal accompaniments", price: "$48" },
    { name: "Soufflé du Jour", desc: "Ask your server for today\'s creation", price: "$28" },
  ],
};

export default function Menu() {
  const [cat, setCat] = useState("Starters");
  return <div className="min-h-screen py-24 px-8">
    <SEO title="Menu" />
    <div className="max-w-5xl mx-auto">
      <div className="text-center mb-12">
        <div className="flex items-center justify-center gap-3 mb-4"><span className="w-12 h-px bg-yellow-600" /><p className="text-yellow-500 text-xs tracking-[0.3em] uppercase">Our Menu</p><span className="w-12 h-px bg-yellow-600" /></div>
        <h1 className="font-serif text-5xl font-bold">The <span className="text-gradient">Experience</span></h1>
        <p className="text-gray-500 mt-4 font-serif italic">Seasonal ingredients. Exceptional craft.</p>
      </div>
      <div className="flex justify-center gap-3 mb-12">
        {Object.keys(MENU).map(c => <button key={c} onClick={() => setCat(c)} className={`px-6 py-2.5 text-sm tracking-widest uppercase border transition-all ${cat === c ? "bg-yellow-600 text-black border-yellow-600 font-semibold" : "border-yellow-600/20 text-gray-400 hover:border-yellow-600/50 hover:text-yellow-400"}`}>{c}</button>)}
      </div>
      <div className="space-y-4">
        {MENU[cat as keyof typeof MENU].map(item => <div key={item.name} className="flex items-start justify-between p-6 rounded-xl border border-yellow-600/10 hover:border-yellow-600/25 transition-all group">
          <div><h3 className="font-serif text-white text-xl font-bold group-hover:text-yellow-400 transition-colors">{item.name}</h3><p className="text-gray-500 text-sm mt-1 italic">{item.desc}</p></div>
          <span className="text-yellow-400 font-bold text-lg flex-shrink-0 ml-8">{item.price}</span>
        </div>)}
      </div>
      <p className="text-center text-gray-700 text-sm mt-8 italic">Menu changes seasonally. Please inform us of any dietary requirements.</p>
    </div>
  </div>;
}
''',
"frontend/src/pages/Reservations.tsx": '''import React, { useState } from "react";
import SEO from "../components/layout/SEO";
import Button from "../components/ui/Button";
import Toast from "../components/ui/Toast";

export default function Reservations() {
  const [form, setForm] = useState({ name: "", email: "", phone: "", date: "", time: "", guests: "2", occasion: "", requests: "" });
  const [loading, setLoading] = useState(false);
  const [toast, setToast] = useState<{ message: string; type: "success" | "error" } | null>(null);

  const submit = async (e: React.FormEvent) => {
    e.preventDefault(); setLoading(true);
    await new Promise(r => setTimeout(r, 1000));
    setToast({ message: `Thank you ${form.name}! Your reservation for ${form.guests} on ${form.date} at ${form.time} is confirmed. A confirmation has been sent to ${form.email}.`, type: "success" });
    setForm({ name: "", email: "", phone: "", date: "", time: "", guests: "2", occasion: "", requests: "" });
    setLoading(false);
  };

  const inputCls = "w-full px-4 py-3 bg-transparent border border-yellow-600/20 text-white text-sm focus:outline-none focus:border-yellow-600 transition-colors";

  return <div className="min-h-screen py-24 px-8">
    <SEO title="Reservations" />
    {toast && <Toast message={toast.message} type={toast.type} onClose={() => setToast(null)} />}
    <div className="max-w-2xl mx-auto">
      <div className="text-center mb-12">
        <div className="flex items-center justify-center gap-3 mb-4"><span className="w-12 h-px bg-yellow-600" /><p className="text-yellow-500 text-xs tracking-[0.3em] uppercase">Reserve</p><span className="w-12 h-px bg-yellow-600" /></div>
        <h1 className="font-serif text-5xl font-bold">Book a <span className="text-gradient">Table</span></h1>
        <p className="text-gray-500 mt-4 font-serif italic">Reserve your unforgettable evening</p>
      </div>
      <div className="border border-yellow-600/15 p-8">
        <form onSubmit={submit} className="flex flex-col gap-5">
          <div className="grid grid-cols-2 gap-5">
            <div><label className="text-yellow-600 text-xs tracking-[0.2em] uppercase block mb-2">Name</label><input value={form.name} onChange={e => setForm(f => ({ ...f, name: e.target.value }))} required className={inputCls} placeholder="Your full name" /></div>
            <div><label className="text-yellow-600 text-xs tracking-[0.2em] uppercase block mb-2">Email</label><input type="email" value={form.email} onChange={e => setForm(f => ({ ...f, email: e.target.value }))} required className={inputCls} placeholder="your@email.com" /></div>
          </div>
          <div><label className="text-yellow-600 text-xs tracking-[0.2em] uppercase block mb-2">Phone</label><input type="tel" value={form.phone} onChange={e => setForm(f => ({ ...f, phone: e.target.value }))} className={inputCls} placeholder="+1 (555) 000-0000" /></div>
          <div className="grid grid-cols-3 gap-5">
            <div><label className="text-yellow-600 text-xs tracking-[0.2em] uppercase block mb-2">Date</label><input type="date" value={form.date} onChange={e => setForm(f => ({ ...f, date: e.target.value }))} required className={inputCls} /></div>
            <div><label className="text-yellow-600 text-xs tracking-[0.2em] uppercase block mb-2">Time</label>
              <select value={form.time} onChange={e => setForm(f => ({ ...f, time: e.target.value }))} required className={inputCls + " bg-black"}>
                <option value="">Select</option>
                {["6:00 PM", "6:30 PM", "7:00 PM", "7:30 PM", "8:00 PM", "8:30 PM", "9:00 PM", "9:30 PM"].map(t => <option key={t} value={t}>{t}</option>)}
              </select>
            </div>
            <div><label className="text-yellow-600 text-xs tracking-[0.2em] uppercase block mb-2">Guests</label>
              <select value={form.guests} onChange={e => setForm(f => ({ ...f, guests: e.target.value }))} className={inputCls + " bg-black"}>
                {["1", "2", "3", "4", "5", "6", "7", "8"].map(n => <option key={n} value={n}>{n} {n === "1" ? "Guest" : "Guests"}</option>)}
              </select>
            </div>
          </div>
          <div><label className="text-yellow-600 text-xs tracking-[0.2em] uppercase block mb-2">Special Occasion</label>
            <select value={form.occasion} onChange={e => setForm(f => ({ ...f, occasion: e.target.value }))} className={inputCls + " bg-black"}>
              <option value="">Select (optional)</option>
              {["Birthday", "Anniversary", "Proposal", "Business Dinner", "Date Night", "Celebration"].map(o => <option key={o} value={o}>{o}</option>)}
            </select>
          </div>
          <div><label className="text-yellow-600 text-xs tracking-[0.2em] uppercase block mb-2">Special Requests</label>
            <textarea rows={3} value={form.requests} onChange={e => setForm(f => ({ ...f, requests: e.target.value }))} className={inputCls + " resize-none"} placeholder="Dietary restrictions, allergies, seating preferences..." />
          </div>
          <Button type="submit" loading={loading} size="lg" className="w-full bg-yellow-600 hover:bg-yellow-500 text-black font-bold border-0 tracking-widest uppercase text-sm">Confirm Reservation</Button>
        </form>
      </div>
    </div>
  </div>;
}
''',
"frontend/src/pages/About.tsx": '''import React from "react";
import SEO from "../components/layout/SEO";

const TEAM = [
  { name: "Chef Marco Rossi", role: "Executive Chef", img: "https://images.unsplash.com/photo-1607631568010-a87245c0daf8?w=400&q=80", bio: "Trained in Paris and Milan, Chef Marco brings 20 years of Michelin-starred experience." },
  { name: "Sofia Laurent", role: "Sommelier", img: "https://images.unsplash.com/photo-1438761681033-6461ffad8d80?w=400&q=80", bio: "An award-winning sommelier with expertise in French and Italian viticulture." },
  { name: "James Chen", role: "Pastry Chef", img: "https://images.unsplash.com/photo-1507003211169-0a1dd7228f2d?w=400&q=80", bio: "Pastry artisan specializing in chocolate sculpture and deconstructed classics." },
];

export default function About() {
  return <div className="min-h-screen">
    <SEO title="Our Story" />
    <div className="relative h-96">
      <img src="https://images.unsplash.com/photo-1424847651672-bf20a4b0982b?w=1800&q=80" alt="Restaurant" className="w-full h-full object-cover opacity-30" />
      <div className="absolute inset-0 bg-gradient-to-b from-transparent to-black" />
      <div className="absolute bottom-12 left-0 right-0 text-center">
        <div className="flex items-center justify-center gap-3 mb-4"><span className="w-12 h-px bg-yellow-600" /><p className="text-yellow-500 text-xs tracking-[0.3em] uppercase">Our Story</p><span className="w-12 h-px bg-yellow-600" /></div>
        <h1 className="font-serif text-5xl font-bold text-white">A Legacy of <span className="text-yellow-400">Excellence</span></h1>
      </div>
    </div>
    <div className="py-20 px-8">
      <div className="max-w-5xl mx-auto">
        <div className="grid grid-cols-1 lg:grid-cols-2 gap-16 items-center mb-20">
          <div>
            <p className="text-gray-400 leading-relaxed mb-6 text-lg font-serif italic">{"{{DESCRIPTION}}"}</p>
            <p className="text-gray-600 leading-relaxed">{"{{SITE_NAME}}"} was born from a simple belief: that dining should be a transcendent experience. Since 2018, we have pursued that belief relentlessly — from the farmers who grow our ingredients to the hands that plate each dish.</p>
          </div>
          <div className="grid grid-cols-2 gap-4">
            {[{ label: "Years", val: "15+" }, { label: "Michelin Stars", val: "3" }, { label: "Guests", val: "50K+" }, { label: "Wines", val: "120+" }].map(({ label, val }) => (
              <div key={label} className="border border-yellow-600/15 p-5 text-center"><p className="font-serif text-3xl font-bold text-yellow-400 mb-1">{val}</p><p className="text-gray-600 text-xs uppercase tracking-wider">{label}</p></div>
            ))}
          </div>
        </div>
        <div className="mb-12">
          <div className="text-center mb-10"><div className="flex items-center justify-center gap-3 mb-3"><span className="w-12 h-px bg-yellow-600" /><p className="text-yellow-500 text-xs tracking-[0.3em] uppercase">The Team</p><span className="w-12 h-px bg-yellow-600" /></div><h2 className="font-serif text-4xl font-bold text-white">Culinary <span className="text-gradient">Artists</span></h2></div>
          <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
            {TEAM.map(m => <div key={m.name} className="text-center group">
              <div className="w-32 h-32 rounded-full overflow-hidden mx-auto mb-4 ring-2 ring-yellow-600/20 group-hover:ring-yellow-600/50 transition-all">
                <img src={m.img} alt={m.name} className="w-full h-full object-cover" />
              </div>
              <h3 className="font-serif text-white text-lg font-bold">{m.name}</h3>
              <p className="text-yellow-600 text-sm mb-2">{m.role}</p>
              <p className="text-gray-600 text-xs leading-relaxed">{m.bio}</p>
            </div>)}
          </div>
        </div>
      </div>
    </div>
  </div>;
}
''',
"frontend/src/pages/Gallery.tsx": '''import React, { useState } from "react";
import SEO from "../components/layout/SEO";

const IMAGES = [
  { src: "https://images.unsplash.com/photo-1414235077428-338989a2e8c0?w=800&q=80", alt: "Restaurant ambiance", cat: "Ambiance" },
  { src: "https://images.unsplash.com/photo-1544025162-d76694265947?w=800&q=80", alt: "Wagyu beef", cat: "Dishes" },
  { src: "https://images.unsplash.com/photo-1565299507177-b0ac66763828?w=800&q=80", alt: "Lobster dish", cat: "Dishes" },
  { src: "https://images.unsplash.com/photo-1476124369491-e7addf5db371?w=800&q=80", alt: "Risotto", cat: "Dishes" },
  { src: "https://images.unsplash.com/photo-1424847651672-bf20a4b0982b?w=800&q=80", alt: "Dining room", cat: "Ambiance" },
  { src: "https://images.unsplash.com/photo-1551218808-94e220e084d2?w=800&q=80", alt: "Wine cellar", cat: "Wine" },
  { src: "https://images.unsplash.com/photo-1560717845-968823efbee1?w=800&q=80", alt: "Dessert", cat: "Desserts" },
  { src: "https://images.unsplash.com/photo-1547592180-85f173990554?w=800&q=80", alt: "Kitchen", cat: "Kitchen" },
  { src: "https://images.unsplash.com/photo-1504674900247-0877df9cc836?w=800&q=80", alt: "Plating", cat: "Dishes" },
];

const CATS = ["All", "Ambiance", "Dishes", "Desserts", "Wine"];

export default function Gallery() {
  const [cat, setCat] = useState("All");
  const [lightbox, setLightbox] = useState<string | null>(null);
  const filtered = IMAGES.filter(i => cat === "All" || i.cat === cat);

  return <div className="min-h-screen py-24 px-8">
    <SEO title="Gallery" />
    {lightbox && <div className="fixed inset-0 z-50 flex items-center justify-center bg-black/95" onClick={() => setLightbox(null)}>
      <img src={lightbox} alt="" className="max-h-[85vh] max-w-[85vw] rounded object-contain" />
      <button className="absolute top-6 right-6 text-white text-4xl leading-none">&times;</button>
    </div>}
    <div className="max-w-7xl mx-auto">
      <div className="text-center mb-12">
        <div className="flex items-center justify-center gap-3 mb-4"><span className="w-12 h-px bg-yellow-600" /><p className="text-yellow-500 text-xs tracking-[0.3em] uppercase">Gallery</p><span className="w-12 h-px bg-yellow-600" /></div>
        <h1 className="font-serif text-5xl font-bold text-white">A Feast for <span className="text-gradient">the Eyes</span></h1>
      </div>
      <div className="flex justify-center gap-3 mb-10 flex-wrap">
        {CATS.map(c => <button key={c} onClick={() => setCat(c)} className={`px-5 py-2 text-xs tracking-widest uppercase border transition-all ${cat === c ? "bg-yellow-600 text-black border-yellow-600" : "border-yellow-600/20 text-gray-500 hover:border-yellow-600/50 hover:text-yellow-400"}`}>{c}</button>)}
      </div>
      <div className="columns-1 md:columns-2 lg:columns-3 gap-4 space-y-4">
        {filtered.map((img, i) => <div key={i} className="break-inside-avoid group cursor-pointer overflow-hidden rounded" onClick={() => setLightbox(img.src)}>
          <img src={img.src} alt={img.alt} className="w-full object-cover transition-transform duration-500 group-hover:scale-105" />
        </div>)}
      </div>
    </div>
  </div>;
}
''',
"frontend/src/pages/Contact.tsx": '''import React, { useState } from "react";
import SEO from "../components/layout/SEO";
import Button from "../components/ui/Button";
import Toast from "../components/ui/Toast";

export default function Contact() {
  const [form, setForm] = useState({ name: "", email: "", subject: "", message: "" });
  const [loading, setLoading] = useState(false);
  const [toast, setToast] = useState<{ message: string; type: "success" | "error" } | null>(null);

  const submit = async (e: React.FormEvent) => {
    e.preventDefault(); setLoading(true);
    try {
      const r = await fetch("/api/v1/contact", { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify(form) });
      const d = await r.json();
      setToast({ message: d.message || "Message sent!", type: r.ok ? "success" : "error" });
      if (r.ok) setForm({ name: "", email: "", subject: "", message: "" });
    } catch { setToast({ message: "Error", type: "error" }); }
    finally { setLoading(false); }
  };

  const inputCls = "w-full px-4 py-3 bg-transparent border border-yellow-600/20 text-white text-sm focus:outline-none focus:border-yellow-600 transition-colors";

  return <div className="min-h-screen py-24 px-8">
    <SEO title="Contact" />
    {toast && <Toast message={toast.message} type={toast.type} onClose={() => setToast(null)} />}
    <div className="max-w-5xl mx-auto">
      <div className="text-center mb-12">
        <div className="flex items-center justify-center gap-3 mb-4"><span className="w-12 h-px bg-yellow-600" /><p className="text-yellow-500 text-xs tracking-[0.3em] uppercase">Contact</p><span className="w-12 h-px bg-yellow-600" /></div>
        <h1 className="font-serif text-5xl font-bold text-white">Get in <span className="text-gradient">Touch</span></h1>
      </div>
      <div className="grid grid-cols-1 lg:grid-cols-3 gap-8">
        <div className="flex flex-col gap-5">
          {[["📧", "Email", "{{EMAIL}}"], ["📞", "Phone", "{{PHONE}}"], ["📍", "Address", "{{ADDRESS}}"], ["🕐", "Hours", "Tue-Sun: 6PM – 11PM"]].map(([icon, label, value]) => (
            <div key={label as string} className="border border-yellow-600/10 p-5">
              <span className="text-2xl block mb-2">{icon}</span>
              <p className="text-yellow-600 text-xs uppercase tracking-widest mb-1">{label}</p>
              <p className="text-white text-sm">{value}</p>
            </div>
          ))}
        </div>
        <div className="lg:col-span-2 border border-yellow-600/10 p-8">
          <h2 className="font-serif text-2xl text-white mb-6">Send a Message</h2>
          <form onSubmit={submit} className="flex flex-col gap-4">
            <div className="grid grid-cols-2 gap-4">
              <div><label className="text-yellow-600 text-xs tracking-widest uppercase block mb-2">Name</label><input value={form.name} onChange={e => setForm(f => ({ ...f, name: e.target.value }))} required className={inputCls} /></div>
              <div><label className="text-yellow-600 text-xs tracking-widest uppercase block mb-2">Email</label><input type="email" value={form.email} onChange={e => setForm(f => ({ ...f, email: e.target.value }))} required className={inputCls} /></div>
            </div>
            <div><label className="text-yellow-600 text-xs tracking-widest uppercase block mb-2">Subject</label><input value={form.subject} onChange={e => setForm(f => ({ ...f, subject: e.target.value }))} className={inputCls} /></div>
            <div><label className="text-yellow-600 text-xs tracking-widest uppercase block mb-2">Message</label><textarea rows={5} value={form.message} onChange={e => setForm(f => ({ ...f, message: e.target.value }))} required className={inputCls + " resize-none"} /></div>
            <Button type="submit" loading={loading} className="w-full bg-yellow-600 hover:bg-yellow-500 text-black font-bold border-0 tracking-widest uppercase">Send Message</Button>
          </form>
        </div>
      </div>
    </div>
  </div>;
}
''',
}



# ─────────────────────────────────────────────────────────────────────────────
# TEMPLATE 6: CORPORATE (Deep blue + silver, authority site)
# ─────────────────────────────────────────────────────────────────────────────

CORPORATE_TEMPLATE: Dict[str, str] = {
"frontend/src/index.css": '''@tailwind base;
@tailwind components;
@tailwind utilities;

@layer base {
  * { box-sizing: border-box; margin: 0; padding: 0; }
  html { scroll-behavior: smooth; }
  body { font-family: "Inter", sans-serif; -webkit-font-smoothing: antialiased; background: #03070f; color: #e2e8f0; }
  ::-webkit-scrollbar { width: 6px; }
  ::-webkit-scrollbar-track { background: #03070f; }
  ::-webkit-scrollbar-thumb { background: #1e3a5f; border-radius: 3px; }
}

@layer components {
  .text-gradient { background: linear-gradient(135deg, #60a5fa, #93c5fd); -webkit-background-clip: text; -webkit-text-fill-color: transparent; background-clip: text; }
  .glass { background: rgba(3,7,15,0.85); backdrop-filter: blur(12px); border: 1px solid rgba(96,165,250,0.08); }
  .card { background: rgba(8,15,30,0.8); border: 1px solid rgba(96,165,250,0.08); border-radius: 0.75rem; }
  .hover-lift { transition: transform 0.3s ease, box-shadow 0.3s ease; }
  .hover-lift:hover { transform: translateY(-4px); box-shadow: 0 20px 50px rgba(96,165,250,0.08); }
}
''',
"frontend/src/App.tsx": '''import React from "react";
import { BrowserRouter, Routes, Route, Link, useLocation } from "react-router-dom";
import { AppProvider } from "./contexts/AppContext";
import ScrollToTop from "./components/layout/ScrollToTop";
import PageTransition from "./components/layout/PageTransition";
import Home from "./pages/Home";
import Services from "./pages/Services";
import About from "./pages/About";
import CaseStudies from "./pages/CaseStudies";
import Team from "./pages/Team";
import Contact from "./pages/Contact";
import { useScrollPosition } from "./hooks/useScrollPosition";

function NavBar() {
  const [open, setOpen] = React.useState(false);
  const { isScrolled } = useScrollPosition();
  const loc = useLocation();
  const links = [{ href: "/", label: "Home" }, { href: "/services", label: "Services" }, { href: "/about", label: "About" }, { href: "/case-studies", label: "Case Studies" }, { href: "/team", label: "Team" }];
  return <nav className={`fixed top-0 left-0 right-0 z-50 transition-all duration-300 ${isScrolled ? "glass shadow-sm" : "bg-transparent"}`}>
    <div className="max-w-7xl mx-auto px-6 py-5 flex items-center justify-between">
      <Link to="/" className="flex items-center gap-2">
        <div className="w-8 h-8 bg-gradient-to-br from-blue-500 to-blue-700 rounded flex items-center justify-center text-white font-bold text-sm">{"{{SITE_NAME}}"[0]}</div>
        <span className="text-white font-bold tracking-wide">{"{{SITE_NAME}}"}</span>
      </Link>
      <div className="hidden md:flex items-center gap-7">
        {links.map(({ href, label }) => <Link key={href} to={href} className={`text-sm font-medium transition-colors ${loc.pathname === href ? "text-blue-400" : "text-slate-400 hover:text-white"}`}>{label}</Link>)}
        <Link to="/contact" className="px-5 py-2.5 rounded bg-blue-600 text-white text-sm font-semibold hover:bg-blue-700 transition-colors">Contact Us</Link>
      </div>
      <button className="md:hidden text-slate-400 p-2" onClick={() => setOpen(!open)}>
        <svg className="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d={open ? "M6 18L18 6M6 6l12 12" : "M4 6h16M4 12h16M4 18h16"} /></svg>
      </button>
    </div>
    {open && <div className="md:hidden glass border-t border-blue-500/10 px-6 py-4 flex flex-col gap-3">
      {links.map(({ href, label }) => <Link key={href} to={href} className="text-slate-300 hover:text-white py-2" onClick={() => setOpen(false)}>{label}</Link>)}
    </div>}
  </nav>;
}

export default function App() {
  return <AppProvider>
    <BrowserRouter>
      <div className="min-h-screen bg-[#03070f]">
        <NavBar /><ScrollToTop />
        <main className="pt-16"><PageTransition><Routes>
          <Route path="/" element={<Home />} />
          <Route path="/services" element={<Services />} />
          <Route path="/about" element={<About />} />
          <Route path="/case-studies" element={<CaseStudies />} />
          <Route path="/team" element={<Team />} />
          <Route path="/contact" element={<Contact />} />
        </Routes></PageTransition></main>
        <footer className="border-t border-blue-500/10 py-12 px-6 mt-8">
          <div className="max-w-7xl mx-auto grid grid-cols-1 md:grid-cols-4 gap-8 mb-8">
            <div className="md:col-span-2"><div className="flex items-center gap-2 mb-3"><div className="w-7 h-7 bg-blue-600 rounded flex items-center justify-center text-white font-bold text-xs">{"{{SITE_NAME}}"[0]}</div><span className="text-white font-bold">{"{{SITE_NAME}}"}</span></div><p className="text-slate-500 text-sm max-w-xs">{"{{TAGLINE}}"}</p></div>
            {[["Services", ["Consulting", "Strategy", "Technology", "Support"]], ["Company", ["About", "Team", "Careers", "Contact"]]].map(([title, items]) => (
              <div key={title as string}><p className="text-slate-300 font-semibold text-sm mb-3 uppercase tracking-wider">{title}</p><div className="flex flex-col gap-2">{(items as string[]).map(i => <Link key={i} to="/" className="text-slate-500 hover:text-slate-300 text-sm">{i}</Link>)}</div></div>
            ))}
          </div>
          <div className="border-t border-blue-500/10 pt-5 flex justify-between">
            <p className="text-slate-700 text-sm">© 2024 {"{{SITE_NAME}}"}. All rights reserved.</p>
            <div className="flex gap-4">{["{{EMAIL}}", "{{PHONE}}"].map(c => <span key={c} className="text-slate-600 text-sm">{c}</span>)}</div>
          </div>
        </footer>
      </div>
    </BrowserRouter>
  </AppProvider>;
}
''',
"frontend/src/pages/Home.tsx": '''import React from "react";
import { Link } from "react-router-dom";
import SEO from "../components/layout/SEO";
import AnimatedCounter from "../components/sections/AnimatedCounter";
import Button from "../components/ui/Button";
import Badge from "../components/ui/Badge";

const SERVICES = [
  { icon: "📊", title: "Strategic Consulting", desc: "Data-driven insights that transform business outcomes and drive sustainable growth." },
  { icon: "⚙️", title: "Technology Solutions", desc: "Enterprise-grade software and infrastructure built for scale and reliability." },
  { icon: "🎯", title: "Digital Transformation", desc: "End-to-end digital strategy execution that modernizes your operations." },
  { icon: "🔒", title: "Risk Management", desc: "Comprehensive risk assessment and mitigation frameworks for enterprise clients." },
];

const CLIENTS = ["Fortune 500", "Global Banks", "Gov. Agencies", "Tech Leaders", "Healthcare", "Energy Cos"];

export default function Home() {
  return <div>
    <SEO title="Home" description="{{TAGLINE}}" />
    <section className="relative min-h-screen flex items-center overflow-hidden">
      <div className="absolute inset-0">
        <div className="absolute top-0 right-0 w-[600px] h-[600px] bg-blue-600/5 rounded-full blur-3xl" />
        <div className="absolute bottom-0 left-0 w-[400px] h-[400px] bg-blue-800/5 rounded-full blur-3xl" />
        <div className="absolute inset-0" style={{ backgroundImage: "linear-gradient(rgba(96,165,250,0.03) 1px, transparent 1px), linear-gradient(90deg, rgba(96,165,250,0.03) 1px, transparent 1px)", backgroundSize: "60px 60px" }} />
      </div>
      <div className="relative max-w-7xl mx-auto px-6 pt-16 pb-24">
        <div className="max-w-4xl">
          <Badge variant="info" className="mb-6 animate-fadeInUp">Trusted by 500+ Enterprise Clients</Badge>
          <h1 className="text-5xl md:text-7xl font-bold text-white leading-tight mb-6 animate-fadeInUp">
            {"{{SITE_NAME}}"}<br /><span className="text-gradient">Excellence</span><br />in Every Detail.
          </h1>
          <p className="text-xl text-slate-400 max-w-2xl leading-relaxed mb-10 animate-fadeInUp">{"{{TAGLINE}}"} We partner with industry leaders to build strategies, systems, and teams that endure.</p>
          <div className="flex flex-wrap gap-4 animate-fadeInUp">
            <Link to="/contact"><Button variant="primary" size="lg">Schedule a Consultation</Button></Link>
            <Link to="/case-studies"><Button variant="secondary" size="lg">View Case Studies</Button></Link>
          </div>
        </div>
        <div className="mt-20 grid grid-cols-2 md:grid-cols-4 gap-5">
          {[{ end: 500, suffix: "+", label: "Enterprise Clients" }, { end: 25, suffix: "+", label: "Years Experience" }, { end: 98, suffix: "%", label: "Client Retention" }, { end: 50, suffix: "B+", label: "Revenue Generated" }].map(({ end, suffix, label }) => (
            <div key={label} className="card p-5">
              <p className="text-3xl font-bold text-white mb-1"><AnimatedCounter end={end} suffix={suffix} /></p>
              <p className="text-slate-500 text-sm">{label}</p>
            </div>
          ))}
        </div>
      </div>
    </section>
    <section className="py-6 px-6 border-y border-blue-500/10">
      <div className="max-w-7xl mx-auto flex flex-wrap justify-center gap-8">
        {CLIENTS.map(c => <span key={c} className="text-slate-600 text-sm font-semibold uppercase tracking-wider">{c}</span>)}
      </div>
    </section>
    <section className="py-20 px-6">
      <div className="max-w-7xl mx-auto">
        <div className="max-w-2xl mb-12">
          <Badge variant="info" className="mb-4">Services</Badge>
          <h2 className="text-4xl font-bold text-white mb-4">Comprehensive <span className="text-gradient">Solutions</span></h2>
          <p className="text-slate-400">From strategy to implementation, we provide end-to-end expertise that drives measurable results.</p>
        </div>
        <div className="grid grid-cols-1 md:grid-cols-2 gap-5">
          {SERVICES.map((s, i) => <div key={s.title} className="card p-7 hover-lift hover:border-blue-500/25 transition-all animate-fadeInUp" style={{ animationDelay: `${i * 0.1}s` }}>
            <div className="text-3xl mb-4">{s.icon}</div>
            <h3 className="text-white font-bold text-xl mb-2">{s.title}</h3>
            <p className="text-slate-500 leading-relaxed">{s.desc}</p>
            <div className="mt-4"><Link to="/services" className="text-blue-400 text-sm hover:text-blue-300 transition-colors">Learn more →</Link></div>
          </div>)}
        </div>
      </div>
    </section>
    <section className="py-20 px-6 bg-blue-950/10 border-y border-blue-500/10">
      <div className="max-w-3xl mx-auto text-center">
        <h2 className="text-4xl md:text-5xl font-bold text-white mb-6">Ready to <span className="text-gradient">Transform</span><br />Your Business?</h2>
        <p className="text-slate-400 text-lg mb-8">Schedule a complimentary strategy session with our senior consultants.</p>
        <Link to="/contact"><Button size="lg">Request a Consultation →</Button></Link>
      </div>
    </section>
  </div>;
}
''',
"frontend/src/pages/Services.tsx": '''import React from "react";
import SEO from "../components/layout/SEO";
import Badge from "../components/ui/Badge";

const SERVICES = [
  { icon: "📊", title: "Strategic Consulting", desc: "We work alongside C-suite leadership to define and execute strategies that create lasting competitive advantage.", features: ["Market Analysis", "Growth Strategy", "M&A Advisory", "Organizational Design"], badge: "Core Service" },
  { icon: "⚙️", title: "Technology & Engineering", desc: "Enterprise-grade software architecture and implementation by our team of senior engineers.", features: ["Cloud Architecture", "System Integration", "Custom Software", "Data Engineering"], badge: "Core Service" },
  { icon: "🎯", title: "Digital Transformation", desc: "End-to-end transformation programs that modernize operations and accelerate digital adoption.", features: ["Process Automation", "Change Management", "Training Programs", "KPI Frameworks"], badge: "Popular" },
  { icon: "📈", title: "Performance Analytics", desc: "Data-driven analytics capabilities that turn raw information into actionable intelligence.", features: ["BI Dashboards", "Predictive Modeling", "Data Strategy", "AI/ML Solutions"], badge: null },
  { icon: "🔒", title: "Risk & Compliance", desc: "Comprehensive frameworks to identify, assess, and mitigate enterprise risk across all dimensions.", features: ["Risk Assessment", "Regulatory Compliance", "Cybersecurity", "Audit Support"], badge: null },
  { icon: "🌐", title: "Global Expansion", desc: "Market entry strategy and execution support for companies expanding internationally.", features: ["Market Research", "Localization", "Partner Network", "Go-to-Market"], badge: null },
];

export default function Services() {
  return <div className="min-h-screen py-12 px-6">
    <SEO title="Services" />
    <div className="max-w-7xl mx-auto">
      <div className="text-center mb-16">
        <Badge variant="info" className="mb-4">Our Services</Badge>
        <h1 className="text-5xl font-bold text-white mb-4">Expertise That <span className="text-gradient">Delivers Results</span></h1>
        <p className="text-slate-400 max-w-2xl mx-auto">Twenty-five years of delivering measurable outcomes for the world's leading organizations.</p>
      </div>
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-5">
        {SERVICES.map((s, i) => <div key={s.title} className="card p-7 hover-lift hover:border-blue-500/25 transition-all animate-fadeInUp" style={{ animationDelay: `${i * 0.1}s` }}>
          <div className="flex items-start justify-between mb-4"><span className="text-3xl">{s.icon}</span>{s.badge && <Badge variant="info" size="sm">{s.badge}</Badge>}</div>
          <h3 className="text-white font-bold text-xl mb-2">{s.title}</h3>
          <p className="text-slate-500 text-sm leading-relaxed mb-5">{s.desc}</p>
          <ul className="flex flex-col gap-2">
            {s.features.map(f => <li key={f} className="flex items-center gap-2 text-slate-400 text-sm"><span className="text-blue-400">✓</span>{f}</li>)}
          </ul>
        </div>)}
      </div>
    </div>
  </div>;
}
''',
"frontend/src/pages/About.tsx": '''import React from "react";
import SEO from "../components/layout/SEO";
import AnimatedCounter from "../components/sections/AnimatedCounter";
import Badge from "../components/ui/Badge";

const VALUES = [
  { title: "Integrity", desc: "We hold ourselves to the highest ethical standards in every engagement." },
  { title: "Excellence", desc: "We deliver nothing short of exceptional work, every time." },
  { title: "Partnership", desc: "Your success is our success. We build long-term relationships." },
  { title: "Innovation", desc: "We bring fresh thinking to every challenge we tackle." },
];

export default function About() {
  return <div className="min-h-screen py-12 px-6">
    <SEO title="About Us" />
    <div className="max-w-7xl mx-auto">
      <div className="text-center mb-20">
        <Badge variant="info" className="mb-4">About {"{{SITE_NAME}}"}</Badge>
        <h1 className="text-5xl md:text-6xl font-bold text-white mb-6">{"{{DESCRIPTION}}"}</h1>
      </div>
      <div className="grid grid-cols-2 md:grid-cols-4 gap-5 mb-20">
        {[{ end: 25, suffix: "+", label: "Years Experience" }, { end: 500, suffix: "+", label: "Clients Served" }, { end: 50, suffix: "B+", label: "Value Created" }, { end: 98, suffix: "%", label: "Retention Rate" }].map(({ end, suffix, label }) => (
          <div key={label} className="card p-5 text-center"><p className="text-3xl font-bold text-gradient mb-1"><AnimatedCounter end={end} suffix={suffix} /></p><p className="text-slate-500 text-sm">{label}</p></div>
        ))}
      </div>
      <div className="grid grid-cols-1 lg:grid-cols-2 gap-16 mb-20">
        <div>
          <h2 className="text-3xl font-bold text-white mb-4">Our Mission</h2>
          <p className="text-slate-400 leading-relaxed mb-4">Founded in 1999, {"{{SITE_NAME}}"} has grown from a boutique advisory firm to a global leader in enterprise consulting and technology services. We partner with the world's most ambitious organizations to solve their hardest problems.</p>
          <p className="text-slate-400 leading-relaxed">Our multidisciplinary teams bring together strategy, technology, and domain expertise to deliver outcomes that matter. We measure success by one metric: client results.</p>
        </div>
        <div className="grid grid-cols-2 gap-4">
          {VALUES.map(v => <div key={v.title} className="card p-5"><h3 className="text-white font-semibold mb-2">{v.title}</h3><p className="text-slate-500 text-sm">{v.desc}</p></div>)}
        </div>
      </div>
    </div>
  </div>;
}
''',
"frontend/src/pages/CaseStudies.tsx": '''import React from "react";
import SEO from "../components/layout/SEO";
import Badge from "../components/ui/Badge";

const CASES = [
  { industry: "Financial Services", title: "Global Bank Digital Transformation", desc: "Led a 3-year digital transformation for a top-5 global bank, reducing operational costs by 40% and improving customer NPS by 35 points.", outcome: "$2.4B in savings", img: "https://images.unsplash.com/photo-1559526324-593bc073d938?w=600&q=80" },
  { industry: "Healthcare", title: "Hospital System Operational Excellence", desc: "Redesigned patient flow and supply chain for a 500-bed hospital system, reducing wait times by 60% and increasing capacity by 25%.", outcome: "60% wait time reduction", img: "https://images.unsplash.com/photo-1538108149393-fbbd81895907?w=600&q=80" },
  { industry: "Technology", title: "Tech IPO Strategy & Execution", desc: "Guided a SaaS company from $50M ARR to IPO at $2.8B valuation in 18 months through market positioning and operational scaling.", outcome: "$2.8B IPO", img: "https://images.unsplash.com/photo-1460925895917-afdab827c52f?w=600&q=80" },
];

export default function CaseStudies() {
  return <div className="min-h-screen py-12 px-6">
    <SEO title="Case Studies" />
    <div className="max-w-6xl mx-auto">
      <div className="text-center mb-16">
        <Badge variant="info" className="mb-4">Case Studies</Badge>
        <h1 className="text-5xl font-bold text-white mb-4">Proven <span className="text-gradient">Results</span></h1>
        <p className="text-slate-400 max-w-xl mx-auto">Real outcomes from real engagements with world-class organizations.</p>
      </div>
      <div className="flex flex-col gap-6">
        {CASES.map(c => <div key={c.title} className="card overflow-hidden grid md:grid-cols-3 hover-lift hover:border-blue-500/25 transition-all">
          <div className="h-56 md:h-auto"><img src={c.img} alt={c.title} className="w-full h-full object-cover" /></div>
          <div className="p-7 md:col-span-2 flex flex-col justify-between">
            <div>
              <Badge variant="info" className="mb-3">{c.industry}</Badge>
              <h3 className="text-white font-bold text-2xl mb-3">{c.title}</h3>
              <p className="text-slate-500 leading-relaxed">{c.desc}</p>
            </div>
            <div className="mt-5 pt-5 border-t border-blue-500/10 flex items-center justify-between">
              <div><p className="text-slate-600 text-xs uppercase tracking-wider mb-1">Key Outcome</p><p className="text-blue-400 font-bold text-lg">{c.outcome}</p></div>
            </div>
          </div>
        </div>)}
      </div>
    </div>
  </div>;
}
''',
"frontend/src/pages/Team.tsx": '''import React from "react";
import SEO from "../components/layout/SEO";
import Badge from "../components/ui/Badge";

const TEAM = [
  { name: "Dr. Alexandra Chen", role: "Managing Partner", dept: "Strategy", avatar: "https://images.unsplash.com/photo-1494790108377-be9c29b29330?w=300&q=80", bio: "Harvard MBA. Former McKinsey Partner. 20+ years in strategy consulting.", awards: ["Fortune 50 Under 50", "Global Advisor Award"] },
  { name: "Marcus Williams", role: "Partner, Technology", dept: "Technology", avatar: "https://images.unsplash.com/photo-1507003211169-0a1dd7228f2d?w=300&q=80", bio: "MIT CS. Former Google VP Engineering. Expert in enterprise technology transformation.", awards: ["CTO of the Year 2022"] },
  { name: "Sofia Reyes", role: "Partner, Operations", dept: "Operations", avatar: "https://images.unsplash.com/photo-1438761681033-6461ffad8d80?w=300&q=80", bio: "Wharton MBA. Led digital transformations for 15+ Fortune 500 companies.", awards: ["Top Consultant 2023"] },
  { name: "James Park", role: "Principal, Analytics", dept: "Analytics", avatar: "https://images.unsplash.com/photo-1535713875002-d1d0cf377fde?w=300&q=80", bio: "PhD Statistics, Stanford. Built analytics practices for 3 global firms.", awards: ["Data Leader of the Year"] },
];

export default function Team() {
  return <div className="min-h-screen py-12 px-6">
    <SEO title="Our Team" />
    <div className="max-w-6xl mx-auto">
      <div className="text-center mb-16">
        <Badge variant="info" className="mb-4">Leadership</Badge>
        <h1 className="text-5xl font-bold text-white mb-4">The <span className="text-gradient">Experts</span> Behind the Work</h1>
        <p className="text-slate-400 max-w-xl mx-auto">Seasoned professionals with decades of combined experience at the world's leading firms.</p>
      </div>
      <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
        {TEAM.map(m => <div key={m.name} className="card p-6 flex gap-5 hover-lift hover:border-blue-500/25 transition-all">
          <img src={m.avatar} alt={m.name} className="w-20 h-20 rounded-xl object-cover flex-shrink-0 ring-2 ring-blue-500/15" />
          <div className="flex-1">
            <div className="flex items-start justify-between gap-2 mb-2">
              <div><h3 className="text-white font-bold">{m.name}</h3><p className="text-blue-400 text-sm">{m.role}</p></div>
              <Badge variant="info" size="sm">{m.dept}</Badge>
            </div>
            <p className="text-slate-500 text-sm mb-3">{m.bio}</p>
            <div className="flex flex-wrap gap-2">{m.awards.map(a => <span key={a} className="px-2 py-0.5 rounded bg-blue-500/10 text-blue-400 text-xs">{a}</span>)}</div>
          </div>
        </div>)}
      </div>
    </div>
  </div>;
}
''',
"frontend/src/pages/Contact.tsx": '''import React, { useState } from "react";
import SEO from "../components/layout/SEO";
import Button from "../components/ui/Button";
import Input from "../components/ui/Input";
import Textarea from "../components/ui/Textarea";
import Toast from "../components/ui/Toast";
import Badge from "../components/ui/Badge";

export default function Contact() {
  const [form, setForm] = useState({ name: "", email: "", company: "", subject: "", message: "" });
  const [loading, setLoading] = useState(false);
  const [toast, setToast] = useState<{ message: string; type: "success" | "error" } | null>(null);

  const submit = async (e: React.FormEvent) => {
    e.preventDefault(); setLoading(true);
    try {
      const r = await fetch("/api/v1/contact", { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify(form) });
      const d = await r.json();
      setToast({ message: d.message || "Thank you! We'll be in touch within 24 hours.", type: r.ok ? "success" : "error" });
      if (r.ok) setForm({ name: "", email: "", company: "", subject: "", message: "" });
    } catch { setToast({ message: "Network error. Please try again.", type: "error" }); }
    finally { setLoading(false); }
  };

  return <div className="min-h-screen py-12 px-6">
    <SEO title="Contact" />
    {toast && <Toast message={toast.message} type={toast.type} onClose={() => setToast(null)} />}
    <div className="max-w-6xl mx-auto">
      <div className="text-center mb-16">
        <Badge variant="info" className="mb-4">Contact</Badge>
        <h1 className="text-5xl font-bold text-white mb-4">Let's <span className="text-gradient">Partner Together</span></h1>
        <p className="text-slate-400">Speak with our senior team to discuss how we can help your organization.</p>
      </div>
      <div className="grid grid-cols-1 lg:grid-cols-3 gap-8">
        <div className="flex flex-col gap-4">
          {[{ icon: "📧", t: "Email", v: "{{EMAIL}}" }, { icon: "📞", t: "Phone", v: "{{PHONE}}" }, { icon: "📍", t: "Headquarters", v: "{{ADDRESS}}" }].map(({ icon, t, v }) => (
            <div key={t} className="card p-5"><span className="text-2xl block mb-2">{icon}</span><p className="text-slate-400 text-sm mb-1">{t}</p><p className="text-white font-medium text-sm">{v}</p></div>
          ))}
          <div className="card p-5"><span className="text-2xl block mb-2">🕐</span><p className="text-slate-400 text-sm mb-1">Business Hours</p><p className="text-white text-sm">Monday – Friday<br />9:00 AM – 6:00 PM EST</p></div>
        </div>
        <div className="lg:col-span-2 card p-7">
          <h2 className="text-2xl font-bold text-white mb-6">Request a Consultation</h2>
          <form onSubmit={submit} className="flex flex-col gap-4">
            <div className="grid grid-cols-2 gap-4">
              <Input label="Full Name" value={form.name} onChange={e => setForm(f => ({ ...f, name: e.target.value }))} required placeholder="Your name" />
              <Input label="Email" type="email" value={form.email} onChange={e => setForm(f => ({ ...f, email: e.target.value }))} required placeholder="your@company.com" />
            </div>
            <Input label="Company" value={form.company} onChange={e => setForm(f => ({ ...f, company: e.target.value }))} placeholder="Your organization" />
            <Input label="Subject" value={form.subject} onChange={e => setForm(f => ({ ...f, subject: e.target.value }))} placeholder="How can we help?" />
            <Textarea label="Message" value={form.message} onChange={e => setForm(f => ({ ...f, message: e.target.value }))} required placeholder="Tell us about your challenge..." />
            <Button type="submit" loading={loading} size="lg">Submit Request →</Button>
          </form>
        </div>
      </div>
    </div>
  </div>;
}
''',
}



# ─────────────────────────────────────────────────────────────────────────────
# TEMPLATE 7: AGENCY (Bold neon + dark, creative studio)
# ─────────────────────────────────────────────────────────────────────────────

AGENCY_TEMPLATE: Dict[str, str] = {
"frontend/src/index.css": '''@tailwind base;
@tailwind components;
@tailwind utilities;

@layer base {
  * { box-sizing: border-box; margin: 0; padding: 0; }
  html { scroll-behavior: smooth; }
  body { font-family: "Inter", sans-serif; -webkit-font-smoothing: antialiased; background: #020202; color: #f5f5f5; }
  ::-webkit-scrollbar { width: 6px; }
  ::-webkit-scrollbar-track { background: #020202; }
  ::-webkit-scrollbar-thumb { background: #7c3aed; border-radius: 3px; }
}

@layer components {
  .text-gradient { background: linear-gradient(135deg, #a78bfa, #f472b6); -webkit-background-clip: text; -webkit-text-fill-color: transparent; background-clip: text; }
  .glass { background: rgba(2,2,2,0.85); backdrop-filter: blur(16px); border: 1px solid rgba(124,58,237,0.15); }
  .card { background: rgba(12,8,18,0.9); border: 1px solid rgba(124,58,237,0.1); border-radius: 1rem; }
  .hover-lift { transition: transform 0.3s ease, box-shadow 0.3s ease; }
  .hover-lift:hover { transform: translateY(-6px); box-shadow: 0 30px 60px rgba(124,58,237,0.15); }
  .neon-border { border: 1px solid rgba(167,139,250,0.4); box-shadow: 0 0 20px rgba(167,139,250,0.1); }
}
''',
"frontend/src/App.tsx": '''import React from "react";
import { BrowserRouter, Routes, Route, Link, useLocation } from "react-router-dom";
import { AppProvider } from "./contexts/AppContext";
import ScrollToTop from "./components/layout/ScrollToTop";
import PageTransition from "./components/layout/PageTransition";
import Home from "./pages/Home";
import Work from "./pages/Work";
import Services from "./pages/Services";
import About from "./pages/About";
import Process from "./pages/Process";
import Contact from "./pages/Contact";
import { useScrollPosition } from "./hooks/useScrollPosition";

function NavBar() {
  const [open, setOpen] = React.useState(false);
  const { isScrolled } = useScrollPosition();
  const loc = useLocation();
  const links = [{ href: "/", label: "Home" }, { href: "/work", label: "Work" }, { href: "/services", label: "Services" }, { href: "/about", label: "About" }, { href: "/process", label: "Process" }];
  return <nav className={`fixed top-0 left-0 right-0 z-50 transition-all duration-300 ${isScrolled ? "glass shadow-lg shadow-violet-500/5" : "bg-transparent"}`}>
    <div className="max-w-7xl mx-auto px-6 py-4 flex items-center justify-between">
      <Link to="/" className="text-white font-black text-2xl tracking-tight">{"{{SITE_NAME}}"}<span className="text-violet-400">.</span></Link>
      <div className="hidden md:flex items-center gap-7">
        {links.map(({ href, label }) => <Link key={href} to={href} className={`text-sm font-medium transition-colors ${loc.pathname === href ? "text-violet-400" : "text-gray-400 hover:text-white"}`}>{label}</Link>)}
        <Link to="/contact" className="px-5 py-2.5 rounded-lg bg-gradient-to-r from-violet-600 to-pink-600 text-white text-sm font-semibold hover:opacity-90 shadow-lg shadow-violet-500/25 transition-all">Start a Project</Link>
      </div>
      <button className="md:hidden text-gray-400 p-2" onClick={() => setOpen(!open)}>
        <svg className="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d={open ? "M6 18L18 6M6 6l12 12" : "M4 6h16M4 12h16M4 18h16"} /></svg>
      </button>
    </div>
    {open && <div className="md:hidden glass border-t border-violet-500/10 px-6 py-4 flex flex-col gap-3">
      {links.map(({ href, label }) => <Link key={href} to={href} className="text-gray-300 hover:text-white py-2" onClick={() => setOpen(false)}>{label}</Link>)}
    </div>}
  </nav>;
}

export default function App() {
  return <AppProvider>
    <BrowserRouter>
      <div className="min-h-screen bg-[#020202]">
        <NavBar /><ScrollToTop />
        <main className="pt-16"><PageTransition><Routes>
          <Route path="/" element={<Home />} />
          <Route path="/work" element={<Work />} />
          <Route path="/services" element={<Services />} />
          <Route path="/about" element={<About />} />
          <Route path="/process" element={<Process />} />
          <Route path="/contact" element={<Contact />} />
        </Routes></PageTransition></main>
        <footer className="border-t border-violet-500/10 py-12 px-6 mt-8">
          <div className="max-w-7xl mx-auto flex flex-col md:flex-row justify-between items-center gap-4">
            <p className="text-white font-black text-2xl">{"{{SITE_NAME}}"}<span className="text-violet-400">.</span></p>
            <p className="text-gray-600 text-sm">© 2024 {"{{SITE_NAME}}"}. All rights reserved.</p>
            <p className="text-gray-600 text-sm">{"{{EMAIL}}"}</p>
          </div>
        </footer>
      </div>
    </BrowserRouter>
  </AppProvider>;
}
''',
"frontend/src/pages/Home.tsx": '''import React from "react";
import { Link } from "react-router-dom";
import SEO from "../components/layout/SEO";
import AnimatedCounter from "../components/sections/AnimatedCounter";
import TestimonialCard from "../components/sections/TestimonialCard";
import Button from "../components/ui/Button";
import Badge from "../components/ui/Badge";
import { Testimonial } from "../types";

const TESTIMONIALS: Testimonial[] = [
  { id: 1, name: "David Park", role: "CEO", company: "Nexus", avatar: "https://images.unsplash.com/photo-1507003211169-0a1dd7228f2d?w=80&q=80", content: "They built our entire brand from scratch in 6 weeks. The results exceeded every expectation.", rating: 5 },
  { id: 2, name: "Emma Rodriguez", role: "CMO", company: "Float", avatar: "https://images.unsplash.com/photo-1494790108377-be9c29b29330?w=80&q=80", content: "{{SITE_NAME}} doesn't just deliver work — they deliver transformation. Best agency we've worked with.", rating: 5 },
  { id: 3, name: "James Lee", role: "Founder", company: "Arc", avatar: "https://images.unsplash.com/photo-1535713875002-d1d0cf377fde?w=80&q=80", content: "Our conversion rate tripled after the redesign. Worth every penny and more.", rating: 4.5 },
];

const RECENT_WORK = [
  { title: "Nexus Finance", tag: "Web Design", img: "https://images.unsplash.com/photo-1551288049-bebda4e38f71?w=600&q=80" },
  { title: "Float App", tag: "Brand Identity", img: "https://images.unsplash.com/photo-1611162617474-5b21e879e113?w=600&q=80" },
  { title: "Arc Platform", tag: "Product Design", img: "https://images.unsplash.com/photo-1558655146-d09347e92766?w=600&q=80" },
];

export default function Home() {
  return <div>
    <SEO title="Home" description="We build brands that matter." />
    <section className="relative min-h-screen flex items-center overflow-hidden">
      <div className="absolute inset-0 pointer-events-none">
        <div className="absolute top-1/4 right-0 w-[800px] h-[800px] bg-violet-600/5 rounded-full blur-3xl" />
        <div className="absolute bottom-0 left-0 w-[600px] h-[600px] bg-pink-600/5 rounded-full blur-3xl" />
      </div>
      <div className="relative max-w-7xl mx-auto px-6 pt-20 pb-24">
        <Badge variant="primary" className="mb-8 animate-fadeInUp">✦ {"{{SITE_NAME}}"} Creative Studio</Badge>
        <h1 className="text-6xl md:text-8xl lg:text-9xl font-black text-white leading-[0.9] mb-8 animate-fadeInUp">
          WE BUILD<br />BRANDS<br /><span className="text-gradient">THAT MATTER</span>
        </h1>
        <div className="flex flex-col md:flex-row items-start md:items-end justify-between gap-8">
          <p className="text-gray-400 text-xl max-w-lg leading-relaxed">{"{{TAGLINE}}"} We design and build digital products that captivate audiences and drive growth.</p>
          <div className="flex gap-4">
            <Link to="/work"><Button variant="primary" size="lg">See Our Work →</Button></Link>
            <Link to="/contact"><Button variant="secondary" size="lg">Start a Project</Button></Link>
          </div>
        </div>
        <div className="mt-16 flex gap-12">
          {[{ end: 120, suffix: "+", label: "Projects" }, { end: 8, suffix: " Years", label: "Experience" }, { end: 100, suffix: "%", label: "Client Satisfaction" }].map(({ end, suffix, label }) => <div key={label}>
            <p className="text-4xl font-black text-white"><AnimatedCounter end={end} suffix={suffix} /></p>
            <p className="text-gray-600 text-sm">{label}</p>
          </div>)}
        </div>
      </div>
    </section>
    <section className="py-20 px-6 border-t border-violet-500/10">
      <div className="max-w-7xl mx-auto">
        <div className="flex items-end justify-between mb-10">
          <h2 className="text-4xl font-black text-white">RECENT WORK</h2>
          <Link to="/work" className="text-violet-400 text-sm hover:text-violet-300 transition-colors">View All →</Link>
        </div>
        <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
          {RECENT_WORK.map((w, i) => <div key={w.title} className="group cursor-pointer overflow-hidden rounded-xl neon-border hover-lift transition-all animate-fadeInUp" style={{ animationDelay: `${i * 0.1}s`, height: "320px" }}>
            <div className="relative w-full h-full">
              <img src={w.img} alt={w.title} className="w-full h-full object-cover transition-transform duration-700 group-hover:scale-110" />
              <div className="absolute inset-0 bg-gradient-to-t from-black/80 via-transparent to-transparent" />
              <div className="absolute bottom-5 left-5">
                <Badge variant="primary">{w.tag}</Badge>
                <p className="text-white font-bold text-xl mt-2">{w.title}</p>
              </div>
            </div>
          </div>)}
        </div>
      </div>
    </section>
    <section className="py-20 px-6">
      <div className="max-w-7xl mx-auto">
        <h2 className="text-4xl font-black text-white mb-12">WHAT CLIENTS SAY</h2>
        <div className="grid grid-cols-1 md:grid-cols-3 gap-6">{TESTIMONIALS.map(t => <TestimonialCard key={t.id} testimonial={t} />)}</div>
      </div>
    </section>
    <section className="py-20 px-6 bg-gradient-to-r from-violet-950/20 to-pink-950/20 border-y border-violet-500/10">
      <div className="max-w-4xl mx-auto text-center">
        <h2 className="text-5xl md:text-6xl font-black text-white mb-6">READY TO BUILD<br /><span className="text-gradient">SOMETHING GREAT?</span></h2>
        <p className="text-gray-400 text-lg mb-8">Let's talk about your project. No commitments, just a conversation.</p>
        <Link to="/contact"><Button size="lg">Start a Conversation →</Button></Link>
      </div>
    </section>
  </div>;
}
',
"frontend/src/pages/Services.tsx": '''import React from "react";
import SEO from "../components/layout/SEO";

const SERVICES = [
  { n: "01", title: "Brand Identity", desc: "Strategy, naming, visual systems, and guidelines that build brands people remember.", price: "From $8K" },
  { n: "02", title: "Web Design & Dev", desc: "Custom websites that convert — built fast, performant, and beautiful.", price: "From $15K" },
  { n: "03", title: "Product Design", desc: "UI/UX design for digital products: apps, dashboards, and complex platforms.", price: "From $20K" },
  { n: "04", title: "Motion & Video", desc: "Brand animations, explainer videos, and social content that stop the scroll.", price: "From $5K" },
  { n: "05", title: "Marketing & Growth", desc: "Performance campaigns, content strategy, and SEO that drive measurable results.", price: "From $3K/mo" },
  { n: "06", title: "Creative Direction", desc: "Strategic art direction and creative vision for campaigns and launches.", price: "Custom" },
];

export default function Services() {
  return <div className="min-h-screen py-12 px-6">
    <SEO title="Services" />
    <div className="max-w-6xl mx-auto">
      <div className="mb-16">
        <h1 className="text-6xl font-black text-white mb-3">SERVICES</h1>
        <p className="text-gray-500 text-xl max-w-2xl">Everything you need to build, launch, and grow a world-class brand.</p>
      </div>
      <div className="flex flex-col divide-y divide-violet-500/10">
        {SERVICES.map((s, i) => <div key={s.title} className="py-8 flex flex-col md:flex-row items-start md:items-center gap-4 group hover:pl-4 transition-all cursor-pointer animate-fadeInUp" style={{ animationDelay: `${i * 0.08}s` }}>
          <span className="text-violet-600 font-mono text-sm w-10 flex-shrink-0">{s.n}</span>
          <div className="flex-1">
            <h3 className="text-white font-black text-2xl group-hover:text-gradient transition-all">{s.title}</h3>
            <p className="text-gray-500 text-sm mt-1">{s.desc}</p>
          </div>
          <span className="text-violet-400 font-semibold text-sm">{s.price}</span>
        </div>)}
      </div>
    </div>
  </div>;
}
''',
"frontend/src/pages/About.tsx": '''import React from "react";
import SEO from "../components/layout/SEO";
import AnimatedCounter from "../components/sections/AnimatedCounter";

const TEAM = [
  { name: "Alex Rivera", role: "Creative Director", avatar: "https://images.unsplash.com/photo-1507003211169-0a1dd7228f2d?w=300&q=80" },
  { name: "Maya Chen", role: "Lead Designer", avatar: "https://images.unsplash.com/photo-1494790108377-be9c29b29330?w=300&q=80" },
  { name: "Kai Williams", role: "Development Lead", avatar: "https://images.unsplash.com/photo-1535713875002-d1d0cf377fde?w=300&q=80" },
  { name: "Sofia Park", role: "Strategy Director", avatar: "https://images.unsplash.com/photo-1438761681033-6461ffad8d80?w=300&q=80" },
];

export default function About() {
  return <div className="min-h-screen py-12 px-6">
    <SEO title="About" />
    <div className="max-w-7xl mx-auto">
      <div className="grid grid-cols-1 lg:grid-cols-2 gap-16 items-center mb-24">
        <div>
          <h1 className="text-6xl font-black text-white leading-tight mb-6">WE'RE A STUDIO THAT<br /><span className="text-gradient">GIVES A DAMN</span></h1>
          <p className="text-gray-400 text-lg leading-relaxed mb-6">{"{{DESCRIPTION}}"}</p>
          <p className="text-gray-500 leading-relaxed">Founded in 2016, {"{{SITE_NAME}}"} started with a simple belief: great design changes outcomes. We've since worked with 120+ clients across 18 countries.</p>
        </div>
        <div className="grid grid-cols-2 gap-4">
          {[{ end: 120, suffix: "+", label: "Projects" }, { end: 8, suffix: " Yrs", label: "Experience" }, { end: 18, label: "Countries" }, { end: 100, suffix: "%", label: "Satisfaction" }].map(({ end, suffix, label }) => (
            <div key={label} className="card p-6 text-center neon-border"><p className="text-4xl font-black text-gradient mb-1"><AnimatedCounter end={end} suffix={suffix || ""} /></p><p className="text-gray-500 text-sm">{label}</p></div>
          ))}
        </div>
      </div>
      <h2 className="text-4xl font-black text-white mb-8">THE TEAM</h2>
      <div className="grid grid-cols-2 md:grid-cols-4 gap-5">
        {TEAM.map(m => <div key={m.name} className="group cursor-pointer text-center">
          <div className="overflow-hidden rounded-2xl mb-4 neon-border h-48">
            <img src={m.avatar} alt={m.name} className="w-full h-full object-cover grayscale group-hover:grayscale-0 transition-all duration-500 group-hover:scale-105" />
          </div>
          <h3 className="text-white font-bold">{m.name}</h3>
          <p className="text-violet-400 text-sm">{m.role}</p>
        </div>)}
      </div>
    </div>
  </div>;
}
''',
"frontend/src/pages/Process.tsx": '''import React from "react";
import SEO from "../components/layout/SEO";

const STEPS = [
  { n: "01", title: "Discovery", desc: "We start by understanding your business, goals, and target audience through deep research and stakeholder interviews.", duration: "1-2 weeks" },
  { n: "02", title: "Strategy", desc: "We define the creative and strategic direction — positioning, messaging, and a clear roadmap to success.", duration: "1 week" },
  { n: "03", title: "Design", desc: "Our designers craft concepts and iterate quickly, presenting multiple directions before refining to perfection.", duration: "2-3 weeks" },
  { n: "04", title: "Build", desc: "Our engineers bring designs to life with pixel-perfect precision, writing clean and scalable code.", duration: "2-4 weeks" },
  { n: "05", title: "Launch", desc: "We handle the full launch — QA, deployment, and performance optimization. Then we celebrate.", duration: "1 week" },
  { n: "06", title: "Grow", desc: "Post-launch, we monitor, optimize, and iterate based on real data and user feedback.", duration: "Ongoing" },
];

export default function Process() {
  return <div className="min-h-screen py-12 px-6">
    <SEO title="Our Process" />
    <div className="max-w-5xl mx-auto">
      <div className="mb-16">
        <h1 className="text-6xl font-black text-white mb-3">OUR PROCESS</h1>
        <p className="text-gray-500 text-xl">How we turn ideas into exceptional digital products.</p>
      </div>
      <div className="flex flex-col gap-6">
        {STEPS.map((step, i) => <div key={step.title} className="card p-7 flex gap-6 hover-lift hover:border-violet-500/25 transition-all animate-fadeInUp" style={{ animationDelay: `${i * 0.1}s` }}>
          <div className="text-5xl font-black text-violet-600 opacity-50 w-16 flex-shrink-0">{step.n}</div>
          <div className="flex-1">
            <div className="flex items-center justify-between gap-4 mb-2">
              <h3 className="text-white font-black text-2xl">{step.title}</h3>
              <span className="text-violet-400 text-xs font-medium bg-violet-500/10 px-3 py-1 rounded-full flex-shrink-0">{step.duration}</span>
            </div>
            <p className="text-gray-500 leading-relaxed">{step.desc}</p>
          </div>
        </div>)}
      </div>
    </div>
  </div>;
}
''',
"frontend/src/pages/Contact.tsx": '''import React, { useState } from "react";
import SEO from "../components/layout/SEO";
import Button from "../components/ui/Button";
import Input from "../components/ui/Input";
import Textarea from "../components/ui/Textarea";
import Toast from "../components/ui/Toast";

export default function Contact() {
  const [form, setForm] = useState({ name: "", email: "", subject: "", message: "" });
  const [loading, setLoading] = useState(false);
  const [toast, setToast] = useState<{ message: string; type: "success" | "error" } | null>(null);

  const submit = async (e: React.FormEvent) => {
    e.preventDefault(); setLoading(true);
    try {
      const r = await fetch("/api/v1/contact", { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify(form) });
      const d = await r.json();
      setToast({ message: d.message || "Message sent!", type: r.ok ? "success" : "error" });
      if (r.ok) setForm({ name: "", email: "", subject: "", message: "" });
    } catch { setToast({ message: "Error", type: "error" }); }
    finally { setLoading(false); }
  };

  return <div className="min-h-screen py-12 px-6">
    <SEO title="Contact" />
    {toast && <Toast message={toast.message} type={toast.type} onClose={() => setToast(null)} />}
    <div className="max-w-5xl mx-auto">
      <div className="mb-12">
        <h1 className="text-6xl font-black text-white mb-3">LET'S TALK.</h1>
        <p className="text-gray-500 text-xl">Tell us about your project. We respond within 24 hours.</p>
      </div>
      <div className="grid grid-cols-1 lg:grid-cols-3 gap-8">
        <div className="flex flex-col gap-4">
          {[["📧", "{{EMAIL}}"], ["📞", "{{PHONE}}"], ["📍", "{{ADDRESS}}"]].map(([icon, v]) => (
            <div key={v as string} className="card p-5 neon-border"><span className="text-2xl block mb-1">{icon}</span><p className="text-gray-300 text-sm">{v}</p></div>
          ))}
        </div>
        <div className="lg:col-span-2 card neon-border p-7">
          <h2 className="text-2xl font-black text-white mb-6">START A PROJECT</h2>
          <form onSubmit={submit} className="flex flex-col gap-4">
            <div className="grid grid-cols-2 gap-4">
              <Input label="Name" value={form.name} onChange={e => setForm(f => ({ ...f, name: e.target.value }))} required />
              <Input label="Email" type="email" value={form.email} onChange={e => setForm(f => ({ ...f, email: e.target.value }))} required />
            </div>
            <Input label="Subject" value={form.subject} onChange={e => setForm(f => ({ ...f, subject: e.target.value }))} placeholder="What are you looking to build?" />
            <Textarea label="Message" value={form.message} onChange={e => setForm(f => ({ ...f, message: e.target.value }))} required rows={5} />
            <Button type="submit" loading={loading} size="lg" className="bg-gradient-to-r from-violet-600 to-pink-600 border-0 hover:opacity-90">Send Message →</Button>
          </form>
        </div>
      </div>
    </div>
  </div>;
}
''',
}



# ─────────────────────────────────────────────────────────────────────────────
# TEMPLATE 8: LANDING (Conversion-focused, coral + violet + white)
# ─────────────────────────────────────────────────────────────────────────────

LANDING_TEMPLATE: Dict[str, str] = {
"frontend/src/index.css": '''@tailwind base;
@tailwind components;
@tailwind utilities;

@layer base {
  * { box-sizing: border-box; margin: 0; padding: 0; }
  html { scroll-behavior: smooth; }
  body { font-family: "Inter", sans-serif; -webkit-font-smoothing: antialiased; background: #09090b; color: #fafafa; }
  ::-webkit-scrollbar { width: 6px; }
  ::-webkit-scrollbar-track { background: #09090b; }
  ::-webkit-scrollbar-thumb { background: #ef4444; border-radius: 3px; }
}

@layer components {
  .text-gradient { background: linear-gradient(135deg, #f97316, #ec4899); -webkit-background-clip: text; -webkit-text-fill-color: transparent; background-clip: text; }
  .glass { background: rgba(9,9,11,0.85); backdrop-filter: blur(12px); border: 1px solid rgba(249,115,22,0.1); }
  .card { background: rgba(20,15,10,0.8); border: 1px solid rgba(249,115,22,0.1); border-radius: 1rem; }
  .hover-lift { transition: transform 0.3s ease, box-shadow 0.3s ease; }
  .hover-lift:hover { transform: translateY(-4px); box-shadow: 0 20px 40px rgba(249,115,22,0.1); }
}
''',
"frontend/src/App.tsx": '''import React from "react";
import { BrowserRouter, Routes, Route, Link, useLocation } from "react-router-dom";
import { AppProvider } from "./contexts/AppContext";
import ScrollToTop from "./components/layout/ScrollToTop";
import PageTransition from "./components/layout/PageTransition";
import Home from "./pages/Home";
import Features from "./pages/Features";
import Pricing from "./pages/Pricing";
import Testimonials from "./pages/Testimonials";
import FAQ from "./pages/FAQ";
import Contact from "./pages/Contact";
import { useScrollPosition } from "./hooks/useScrollPosition";
import NewsletterSection from "./components/sections/NewsletterSection";

function NavBar() {
  const [open, setOpen] = React.useState(false);
  const { isScrolled } = useScrollPosition();
  const loc = useLocation();
  const links = [{ href: "/", label: "Home" }, { href: "/features", label: "Features" }, { href: "/pricing", label: "Pricing" }, { href: "/testimonials", label: "Reviews" }, { href: "/faq", label: "FAQ" }];
  return <nav className={`fixed top-0 left-0 right-0 z-50 transition-all duration-300 ${isScrolled ? "glass shadow-sm" : "bg-transparent"}`}>
    <div className="max-w-6xl mx-auto px-6 py-4 flex items-center justify-between">
      <Link to="/" className="flex items-center gap-2">
        <div className="w-8 h-8 rounded-lg bg-gradient-to-br from-orange-500 to-pink-500 flex items-center justify-center text-white font-bold text-sm">{"{{SITE_NAME}}"[0]}</div>
        <span className="text-white font-bold">{"{{SITE_NAME}}"}</span>
      </Link>
      <div className="hidden md:flex items-center gap-6">
        {links.map(({ href, label }) => <Link key={href} to={href} className={`text-sm font-medium transition-colors ${loc.pathname === href ? "text-orange-400" : "text-zinc-400 hover:text-white"}`}>{label}</Link>)}
        <Link to="/contact" className="px-5 py-2.5 rounded-xl bg-gradient-to-r from-orange-500 to-pink-500 text-white text-sm font-semibold hover:opacity-90 shadow-lg transition-all">Get Started Free</Link>
      </div>
      <button className="md:hidden text-zinc-400 p-2" onClick={() => setOpen(!open)}>
        <svg className="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d={open ? "M6 18L18 6M6 6l12 12" : "M4 6h16M4 12h16M4 18h16"} /></svg>
      </button>
    </div>
    {open && <div className="md:hidden glass border-t border-orange-500/10 px-6 py-4 flex flex-col gap-3">
      {links.map(({ href, label }) => <Link key={href} to={href} className="text-zinc-300 hover:text-white py-2" onClick={() => setOpen(false)}>{label}</Link>)}
    </div>}
  </nav>;
}

export default function App() {
  return <AppProvider>
    <BrowserRouter>
      <div className="min-h-screen bg-[#09090b]">
        <NavBar /><ScrollToTop />
        <main className="pt-16"><PageTransition><Routes>
          <Route path="/" element={<Home />} />
          <Route path="/features" element={<Features />} />
          <Route path="/pricing" element={<Pricing />} />
          <Route path="/testimonials" element={<Testimonials />} />
          <Route path="/faq" element={<FAQ />} />
          <Route path="/contact" element={<Contact />} />
        </Routes></PageTransition></main>
        <div className="border-t border-orange-500/10"><NewsletterSection /></div>
        <footer className="border-t border-orange-500/10 py-8 px-6">
          <div className="max-w-6xl mx-auto flex justify-between items-center">
            <p className="text-zinc-600 text-sm">© 2024 {"{{SITE_NAME}}"}. All rights reserved.</p>
            <p className="text-zinc-600 text-sm">{"{{EMAIL}}"}</p>
          </div>
        </footer>
      </div>
    </BrowserRouter>
  </AppProvider>;
}
''',
"frontend/src/pages/Home.tsx": '''import React, { useState } from "react";
import { Link } from "react-router-dom";
import SEO from "../components/layout/SEO";
import AnimatedCounter from "../components/sections/AnimatedCounter";
import Button from "../components/ui/Button";
import Badge from "../components/ui/Badge";
import Toast from "../components/ui/Toast";

const FEATURES = [
  { icon: "⚡", title: "Blazing Fast", desc: "Up and running in minutes. No complex setup required." },
  { icon: "🛡️", title: "Secure by Default", desc: "Enterprise-grade security out of the box." },
  { icon: "📊", title: "Rich Analytics", desc: "Understand your users with beautiful dashboards." },
  { icon: "🔗", title: "Easy Integrations", desc: "Connect to 200+ tools with one click." },
  { icon: "🤝", title: "Collaboration", desc: "Invite your team and work together seamlessly." },
  { icon: "💬", title: "24/7 Support", desc: "Our team is always here when you need help." },
];

export default function Home() {
  const [email, setEmail] = useState("");
  const [loading, setLoading] = useState(false);
  const [toast, setToast] = useState<{ message: string; type: "success" | "error" } | null>(null);

  const subscribe = async (e: React.FormEvent) => {
    e.preventDefault(); setLoading(true);
    await new Promise(r => setTimeout(r, 800));
    setToast({ message: "🎉 You're in! Check your email.", type: "success" });
    setEmail(""); setLoading(false);
  };

  return <div>
    <SEO title="Home" description="{{TAGLINE}}" />
    {toast && <Toast message={toast.message} type={toast.type} onClose={() => setToast(null)} />}
    <section className="relative min-h-screen flex items-center overflow-hidden">
      <div className="absolute inset-0 pointer-events-none">
        <div className="absolute top-1/4 left-1/2 -translate-x-1/2 w-[800px] h-[800px] bg-orange-500/5 rounded-full blur-3xl" />
        <div className="absolute bottom-0 right-0 w-[400px] h-[400px] bg-pink-500/5 rounded-full blur-3xl" />
      </div>
      <div className="relative max-w-5xl mx-auto px-6 pt-16 pb-24 text-center">
        <Badge variant="warning" className="mb-8 animate-fadeInUp">🎉 Now in public beta — join 10,000+ users</Badge>
        <h1 className="text-6xl md:text-8xl font-bold text-white leading-tight mb-6 animate-fadeInUp">
          {"{{SITE_NAME}}"}<br /><span className="text-gradient">The Future</span><br />Starts Here.
        </h1>
        <p className="text-xl text-zinc-400 max-w-2xl mx-auto mb-10 leading-relaxed animate-fadeInUp">{"{{TAGLINE}}"} The all-in-one platform that helps you build, launch, and grow — faster than ever before.</p>
        <form onSubmit={subscribe} className="flex flex-col sm:flex-row gap-3 max-w-md mx-auto mb-6 animate-fadeInUp">
          <input type="email" value={email} onChange={e => setEmail(e.target.value)} placeholder="Enter your email" required className="flex-1 px-5 py-3.5 rounded-xl bg-white/5 border border-white/10 text-white placeholder-zinc-500 focus:outline-none focus:border-orange-500 focus:ring-2 focus:ring-orange-500/30" />
          <Button type="submit" loading={loading} className="bg-gradient-to-r from-orange-500 to-pink-500 border-0 whitespace-nowrap">Get Early Access →</Button>
        </form>
        <p className="text-zinc-600 text-sm animate-fadeInUp">Free forever. No credit card required.</p>
        <div className="mt-16 grid grid-cols-3 gap-6 max-w-2xl mx-auto">
          {[{ end: 10000, suffix: "+", label: "Beta Users" }, { end: 99, suffix: "%", label: "Uptime" }, { end: 4.9, suffix: "/5", label: "Rating", decimals: 1 }].map(({ end, suffix, label, decimals }) => (
            <div key={label} className="card p-4 text-center">
              <p className="text-3xl font-bold text-white"><AnimatedCounter end={end} suffix={suffix} decimals={decimals} /></p>
              <p className="text-zinc-500 text-sm mt-1">{label}</p>
            </div>
          ))}
        </div>
      </div>
    </section>
    <section className="py-20 px-6 border-t border-orange-500/10">
      <div className="max-w-6xl mx-auto">
        <div className="text-center mb-12">
          <h2 className="text-4xl font-bold text-white mb-4">Everything You <span className="text-gradient">Need</span></h2>
          <p className="text-zinc-400 max-w-xl mx-auto">One platform, all the tools — built to help you move fast without breaking things.</p>
        </div>
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
          {FEATURES.map((f, i) => <div key={f.title} className="card p-6 hover-lift hover:border-orange-500/20 transition-all animate-fadeInUp" style={{ animationDelay: `${i * 0.1}s` }}>
            <div className="text-3xl mb-4">{f.icon}</div>
            <h3 className="text-white font-semibold mb-2">{f.title}</h3>
            <p className="text-zinc-500 text-sm leading-relaxed">{f.desc}</p>
          </div>)}
        </div>
      </div>
    </section>
    <section className="py-20 px-6 bg-gradient-to-r from-orange-950/20 to-pink-950/20 border-y border-orange-500/10">
      <div className="max-w-3xl mx-auto text-center">
        <h2 className="text-4xl md:text-5xl font-bold text-white mb-6">Start <span className="text-gradient">Free Today.</span><br />No Credit Card Needed.</h2>
        <p className="text-zinc-400 text-lg mb-8">Join 10,000+ teams already using {"{{SITE_NAME}}"} to build faster.</p>
        <div className="flex flex-wrap gap-4 justify-center">
          <Link to="/contact"><Button size="lg" className="bg-gradient-to-r from-orange-500 to-pink-500 border-0">Get Started Free →</Button></Link>
          <Link to="/features"><Button variant="secondary" size="lg">See All Features</Button></Link>
        </div>
      </div>
    </section>
  </div>;
}
''',
"frontend/src/pages/Features.tsx": '''import React from "react";
import SEO from "../components/layout/SEO";
import Badge from "../components/ui/Badge";

const FEATURES = [
  { icon: "⚡", title: "Instant Setup", desc: "Get started in under 5 minutes. Our guided onboarding walks you through every step.", details: ["Auto-configuration", "Template library", "Import wizard", "One-click deploy"] },
  { icon: "🛡️", title: "Enterprise Security", desc: "Bank-grade security so you can focus on building, not worrying about breaches.", details: ["SOC 2 compliance", "End-to-end encryption", "2FA & SSO", "Audit logs"] },
  { icon: "📊", title: "Advanced Analytics", desc: "Understand exactly what's happening with real-time dashboards and AI insights.", details: ["Live dashboards", "Custom reports", "AI anomaly detection", "Data export"] },
  { icon: "🔗", title: "200+ Integrations", desc: "Connect the tools your team already uses without writing a single line of code.", details: ["Slack, Notion, Linear", "Stripe, Intercom", "GitHub, Vercel", "Zapier & Make"] },
  { icon: "🤝", title: "Team Collaboration", desc: "Work together seamlessly with real-time collaboration and granular permissions.", details: ["Real-time sync", "Role management", "Comments & reviews", "Activity feed"] },
  { icon: "🌍", title: "Global Infrastructure", desc: "Deployed across 12 regions for the fastest experience wherever your users are.", details: ["12 data centers", "Auto-scaling", "99.99% uptime", "CDN included"] },
];

export default function Features() {
  return <div className="min-h-screen py-12 px-6">
    <SEO title="Features" />
    <div className="max-w-6xl mx-auto">
      <div className="text-center mb-16">
        <Badge variant="warning" className="mb-4">Features</Badge>
        <h1 className="text-5xl font-bold text-white mb-4">Built for <span className="text-gradient">Speed & Scale</span></h1>
        <p className="text-zinc-400 max-w-xl mx-auto">Every feature designed to save you time and help you grow faster.</p>
      </div>
      <div className="grid grid-cols-1 md:grid-cols-2 gap-5">
        {FEATURES.map((f, i) => <div key={f.title} className="card p-7 hover-lift hover:border-orange-500/20 transition-all animate-fadeInUp" style={{ animationDelay: `${i * 0.1}s` }}>
          <div className="text-3xl mb-4">{f.icon}</div>
          <h3 className="text-white font-bold text-xl mb-2">{f.title}</h3>
          <p className="text-zinc-500 leading-relaxed mb-4">{f.desc}</p>
          <ul className="grid grid-cols-2 gap-1.5">{f.details.map(d => <li key={d} className="flex items-center gap-1.5 text-zinc-400 text-sm"><span className="text-orange-400 text-xs">✓</span>{d}</li>)}</ul>
        </div>)}
      </div>
    </div>
  </div>;
}
''',
"frontend/src/pages/Pricing.tsx": '''import React, { useState } from "react";
import { Link } from "react-router-dom";
import SEO from "../components/layout/SEO";
import Button from "../components/ui/Button";
import Badge from "../components/ui/Badge";
import { PricingPlan } from "../types";

const PLANS: PricingPlan[] = [
  { id: "free", name: "Free", price: 0, period: "month", description: "Perfect for side projects and experiments.", features: ["Up to 3 projects", "1 team member", "Community support", "Core features", "1GB storage"], cta: "Get Started", featured: false },
  { id: "pro", name: "Pro", price: 19, period: "month", description: "For individuals and small teams who need more.", features: ["Unlimited projects", "Up to 5 members", "Email support", "All features", "50GB storage", "Custom domains"], cta: "Start Free Trial", featured: true },
  { id: "team", name: "Team", price: 49, period: "month", description: "For growing teams with advanced needs.", features: ["Unlimited projects", "Unlimited members", "Priority support", "All features", "500GB storage", "SSO & SAML", "Advanced analytics", "SLA guarantee"], cta: "Start Free Trial", featured: false },
];

export default function Pricing() {
  const [annual, setAnnual] = useState(false);
  return <div className="min-h-screen py-12 px-6">
    <SEO title="Pricing" />
    <div className="max-w-5xl mx-auto">
      <div className="text-center mb-12">
        <Badge variant="warning" className="mb-4">Pricing</Badge>
        <h1 className="text-5xl font-bold text-white mb-4">Simple, <span className="text-gradient">Honest Pricing</span></h1>
        <p className="text-zinc-400 max-w-md mx-auto">No hidden fees. Upgrade, downgrade, or cancel anytime.</p>
        <div className="flex items-center justify-center gap-3 mt-6">
          <span className={`text-sm ${!annual ? "text-white" : "text-zinc-500"}`}>Monthly</span>
          <button onClick={() => setAnnual(!annual)} className={`relative w-12 h-6 rounded-full transition-colors ${annual ? "bg-orange-500" : "bg-zinc-700"}`}>
            <div className={`absolute top-1 w-4 h-4 rounded-full bg-white transition-all ${annual ? "left-7" : "left-1"}`} />
          </button>
          <span className={`text-sm ${annual ? "text-white" : "text-zinc-500"}`}>Annual <Badge variant="success">Save 20%</Badge></span>
        </div>
      </div>
      <div className="grid grid-cols-1 md:grid-cols-3 gap-5">
        {PLANS.map(plan => <div key={plan.id} className={`relative rounded-2xl p-6 flex flex-col ${plan.featured ? "bg-gradient-to-b from-orange-500/10 to-pink-500/5 border-2 border-orange-500/40 shadow-xl shadow-orange-500/10" : "card"}`}>
          {plan.featured && <div className="absolute -top-3 left-1/2 -translate-x-1/2"><Badge variant="warning">Most Popular</Badge></div>}
          <div className="mb-5">
            <h3 className="text-white font-bold text-xl mb-1">{plan.name}</h3>
            <p className="text-zinc-500 text-sm mb-4">{plan.description}</p>
            {plan.price === 0 ? <p className="text-4xl font-bold text-white">Free</p> : (
              <div className="flex items-baseline gap-1">
                <span className="text-zinc-400 text-sm">$</span>
                <span className="text-4xl font-bold text-white">{annual ? Math.round(plan.price * 0.8) : plan.price}</span>
                <span className="text-zinc-400 text-sm">/{plan.period}</span>
              </div>
            )}
          </div>
          <ul className="flex flex-col gap-2.5 flex-1 mb-5">
            {plan.features.map(f => <li key={f} className="flex items-start gap-2 text-zinc-300 text-sm">
              <span className="text-orange-400 mt-0.5 flex-shrink-0">✓</span>{f}
            </li>)}
          </ul>
          <Link to="/contact">
            <Button variant={plan.featured ? "primary" : "secondary"} className={`w-full ${plan.featured ? "bg-gradient-to-r from-orange-500 to-pink-500 border-0" : ""}`}>{plan.cta}</Button>
          </Link>
        </div>)}
      </div>
    </div>
  </div>;
}
''',
"frontend/src/pages/Testimonials.tsx": '''import React from "react";
import SEO from "../components/layout/SEO";
import TestimonialCard from "../components/sections/TestimonialCard";
import { Testimonial } from "../types";

const TESTIMONIALS: Testimonial[] = [
  { id: 1, name: "Sarah Johnson", role: "Founder", company: "LaunchPad", avatar: "https://images.unsplash.com/photo-1494790108377-be9c29b29330?w=80&q=80", content: "Switched from 3 different tools to just this one. Saved $400/month and 10 hours a week. Absolute game-changer.", rating: 5 },
  { id: 2, name: "Marcus Lee", role: "CTO", company: "DevForge", avatar: "https://images.unsplash.com/photo-1507003211169-0a1dd7228f2d?w=80&q=80", content: "The analytics are insane. We discovered a critical drop-off in our onboarding and fixed it in a day. Conversion rate went up 40%.", rating: 5 },
  { id: 3, name: "Emma Wilson", role: "Product Lead", company: "Gridlock", avatar: "https://images.unsplash.com/photo-1438761681033-6461ffad8d80?w=80&q=80", content: "Setup took 4 minutes. I'm not exaggerating. The best onboarding experience I've ever had with a SaaS product.", rating: 5 },
  { id: 4, name: "James Kim", role: "CEO", company: "Apex", avatar: "https://images.unsplash.com/photo-1535713875002-d1d0cf377fde?w=80&q=80", content: "Customer support responded in 8 minutes on a Sunday. That kind of service is why we'll never leave.", rating: 4.5 },
  { id: 5, name: "Lisa Chen", role: "Designer", company: "Studio N", avatar: "https://images.unsplash.com/photo-1580489944761-15a19d654956?w=80&q=80", content: "The UI is so intuitive my whole team was up and running without any training. That's rare.", rating: 5 },
  { id: 6, name: "Tom Rivera", role: "Engineer", company: "ByteCode", avatar: "https://images.unsplash.com/photo-1599566150163-29194dcaad36?w=80&q=80", content: "Integrations with GitHub and Slack work perfectly. It feels like it was designed specifically for dev teams.", rating: 4.5 },
];

export default function Testimonials() {
  return <div className="min-h-screen py-12 px-6">
    <SEO title="Reviews" />
    <div className="max-w-6xl mx-auto">
      <div className="text-center mb-12">
        <h1 className="text-5xl font-bold text-white mb-4">Loved by <span className="text-gradient">10,000+ Teams</span></h1>
        <p className="text-zinc-400">Real reviews from real customers.</p>
      </div>
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-5">
        {TESTIMONIALS.map(t => <TestimonialCard key={t.id} testimonial={t} />)}
      </div>
    </div>
  </div>;
}
''',
"frontend/src/pages/FAQ.tsx": '''import React, { useState } from "react";
import SEO from "../components/layout/SEO";

const FAQS = [
  { q: "Is there a free plan?", a: "Yes! Our Free plan includes up to 3 projects, 1 team member, and core features — no time limit, no credit card required." },
  { q: "Can I cancel anytime?", a: "Absolutely. No long-term contracts. Cancel anytime from your settings and you won't be billed again." },
  { q: "What payment methods do you accept?", a: "We accept all major credit cards (Visa, Mastercard, Amex) and PayPal. Enterprise clients can also pay by invoice." },
  { q: "Is my data secure?", a: "Yes. We're SOC 2 Type II certified, use AES-256 encryption, and run regular security audits. Your data is safe with us." },
  { q: "Can I upgrade or downgrade my plan?", a: "Yes, at any time. Upgrades take effect immediately and you'll be billed pro-rata. Downgrades take effect at the next billing cycle." },
  { q: "Do you offer discounts for nonprofits or startups?", a: "Yes! We offer 50% off for nonprofits and 30% off for early-stage startups. Contact us with proof to apply." },
  { q: "What kind of support do you offer?", a: "Free plan gets community support. Pro gets email support with 24h response. Team gets priority support with 4h SLA." },
  { q: "Can I export my data?", a: "Yes. Export all your data anytime in CSV, JSON, or PDF format. No lock-in, your data belongs to you." },
];

export default function FAQ() {
  const [open, setOpen] = useState<number | null>(null);
  return <div className="min-h-screen py-12 px-6">
    <SEO title="FAQ" />
    <div className="max-w-3xl mx-auto">
      <div className="text-center mb-12">
        <h1 className="text-5xl font-bold text-white mb-4">Frequently Asked <span className="text-gradient">Questions</span></h1>
        <p className="text-zinc-400">Can't find what you need? <span className="text-orange-400 cursor-pointer hover:underline">Contact us.</span></p>
      </div>
      <div className="flex flex-col gap-2">
        {FAQS.map((faq, i) => <div key={i} className={`card border transition-all ${open === i ? "border-orange-500/30" : "hover:border-orange-500/15"}`}>
          <button className="w-full px-6 py-5 flex items-center justify-between gap-4 text-left" onClick={() => setOpen(open === i ? null : i)}>
            <span className="text-white font-medium">{faq.q}</span>
            <span className={`text-zinc-400 transition-transform flex-shrink-0 ${open === i ? "rotate-45" : ""}`}>+</span>
          </button>
          {open === i && <div className="px-6 pb-5"><p className="text-zinc-400 leading-relaxed">{faq.a}</p></div>}
        </div>)}
      </div>
    </div>
  </div>;
}
''',
"frontend/src/pages/Contact.tsx": '''import React, { useState } from "react";
import SEO from "../components/layout/SEO";
import Button from "../components/ui/Button";
import Input from "../components/ui/Input";
import Textarea from "../components/ui/Textarea";
import Toast from "../components/ui/Toast";

export default function Contact() {
  const [form, setForm] = useState({ name: "", email: "", subject: "", message: "" });
  const [loading, setLoading] = useState(false);
  const [toast, setToast] = useState<{ message: string; type: "success" | "error" } | null>(null);

  const submit = async (e: React.FormEvent) => {
    e.preventDefault(); setLoading(true);
    try {
      const r = await fetch("/api/v1/contact", { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify(form) });
      const d = await r.json();
      setToast({ message: d.message || "Sent!", type: r.ok ? "success" : "error" });
      if (r.ok) setForm({ name: "", email: "", subject: "", message: "" });
    } catch { setToast({ message: "Error", type: "error" }); }
    finally { setLoading(false); }
  };

  return <div className="min-h-screen py-12 px-6">
    <SEO title="Contact" />
    {toast && <Toast message={toast.message} type={toast.type} onClose={() => setToast(null)} />}
    <div className="max-w-4xl mx-auto">
      <div className="text-center mb-12">
        <h1 className="text-5xl font-bold text-white mb-3">We'd <span className="text-gradient">Love to Hear</span> From You</h1>
        <p className="text-zinc-400">Support, sales, or just say hi — we reply fast.</p>
      </div>
      <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
        <div className="flex flex-col gap-4">
          {[["📧", "Email Us", "{{EMAIL}}"], ["📞", "Call Us", "{{PHONE}}"], ["💬", "Live Chat", "Available in app"], ["📍", "Office", "{{ADDRESS}}"]].map(([icon, t, v]) => (
            <div key={t as string} className="card p-4"><span className="text-xl block mb-1">{icon}</span><p className="text-zinc-400 text-xs mb-0.5">{t}</p><p className="text-white text-sm font-medium">{v}</p></div>
          ))}
        </div>
        <div className="lg:col-span-2 card p-7">
          <h2 className="text-2xl font-bold text-white mb-6">Send Us a Message</h2>
          <form onSubmit={submit} className="flex flex-col gap-4">
            <div className="grid grid-cols-2 gap-4">
              <Input label="Name" value={form.name} onChange={e => setForm(f => ({ ...f, name: e.target.value }))} required />
              <Input label="Email" type="email" value={form.email} onChange={e => setForm(f => ({ ...f, email: e.target.value }))} required />
            </div>
            <Input label="Subject" value={form.subject} onChange={e => setForm(f => ({ ...f, subject: e.target.value }))} />
            <Textarea label="Message" value={form.message} onChange={e => setForm(f => ({ ...f, message: e.target.value }))} required />
            <Button type="submit" loading={loading} className="bg-gradient-to-r from-orange-500 to-pink-500 border-0 hover:opacity-90">Send Message →</Button>
          </form>
        </div>
      </div>
    </div>
  </div>;
}
''',
}



# ─────────────────────────────────────────────────────────────────────────────
# MAIN GENERATION FUNCTION
# ─────────────────────────────────────────────────────────────────────────────

def generate_template(
    website_type: str,
    selected_words: List[str],
    user_answers: Dict[str, str],
    expectations: str = "",
) -> Dict[str, str]:
    """
    Generate a complete website template (75-80+ files) based on website type.
    
    Args:
        website_type: Type of website (e-commerce, blog, portfolio, saas, restaurant, corporate, agency, landing)
        selected_words: Words selected from the word pile
        user_answers: User's answers to questions
        expectations: User's description of expectations
        
    Returns:
        Dict mapping file paths to file contents
    """
    vars = _extract_vars(website_type, selected_words, user_answers, expectations)
    site_name = vars["SITE_NAME"]
    
    # Build common files shared by all templates
    files: Dict[str, str] = {}
    files.update(_make_frontend_config(site_name, website_type))
    files.update(_make_shared_frontend())
    files.update(_make_backend(website_type, site_name, selected_words))
    
    # Select template-specific files based on website type
    template_map = {
        "e-commerce": ECOMMERCE_TEMPLATE,
        "ecommerce": ECOMMERCE_TEMPLATE,
        "shop": ECOMMERCE_TEMPLATE,
        "store": ECOMMERCE_TEMPLATE,
        "blog": BLOG_TEMPLATE,
        "magazine": BLOG_TEMPLATE,
        "news": BLOG_TEMPLATE,
        "portfolio": PORTFOLIO_TEMPLATE,
        "personal": PORTFOLIO_TEMPLATE,
        "developer": PORTFOLIO_TEMPLATE,
        "saas": SAAS_TEMPLATE,
        "software": SAAS_TEMPLATE,
        "platform": SAAS_TEMPLATE,
        "app": SAAS_TEMPLATE,
        "restaurant": RESTAURANT_TEMPLATE,
        "food": RESTAURANT_TEMPLATE,
        "cafe": RESTAURANT_TEMPLATE,
        "dining": RESTAURANT_TEMPLATE,
        "corporate": CORPORATE_TEMPLATE,
        "business": CORPORATE_TEMPLATE,
        "consulting": CORPORATE_TEMPLATE,
        "company": CORPORATE_TEMPLATE,
        "agency": AGENCY_TEMPLATE,
        "creative": AGENCY_TEMPLATE,
        "studio": AGENCY_TEMPLATE,
        "design": AGENCY_TEMPLATE,
        "landing": LANDING_TEMPLATE,
        "product": LANDING_TEMPLATE,
        "startup": LANDING_TEMPLATE,
    }
    
    template = template_map.get(website_type.lower(), SAAS_TEMPLATE)
    files.update(template)
    
    # Apply variable substitution to all file contents
    result: Dict[str, str] = {}
    for path, content in files.items():
        result[path] = _apply_vars(content, vars)
    
    return result


def _make_shared_frontend() -> Dict[str, str]:
    """Return shared frontend components used by all templates."""
    return {
        "frontend/src/types/index.ts": _make_frontend_config("PLACEHOLDER", "")["frontend/src/types/index.ts"] if "frontend/src/types/index.ts" in _make_frontend_config("PLACEHOLDER", "") else "",
    }


# Patch: _make_shared_frontend should return empty dict since types/utils/hooks/contexts/services/components are all in _make_frontend_config
def _make_shared_frontend() -> Dict[str, str]:
    return {}


# ─────────────────────────────────────────────────────────────────────────────
# Count files helper
# ─────────────────────────────────────────────────────────────────────────────

def count_template_files(website_type: str = "saas") -> int:
    """Count how many files a generated template will contain."""
    files = generate_template(
        website_type=website_type,
        selected_words=["modern", "responsive", "animated"],
        user_answers={"name": "Test Site", "email": "test@test.com"},
        expectations="A great website",
    )
    return len(files)


if __name__ == "__main__":
    for wtype in ["e-commerce", "saas", "portfolio", "blog", "restaurant", "corporate", "agency", "landing"]:
        n = count_template_files(wtype)
        print(f"{wtype}: {n} files")


# ─────────────────────────────────────────────────────────────────────────────
# BACKWARD COMPATIBILITY: TemplateEngine class and get_template_for_type
# ─────────────────────────────────────────────────────────────────────────────

class TemplateEngine:
    """
    Backward-compatible wrapper around generate_template().
    Used by ai_website_generator.py as the hardcoded fallback engine.
    """

    def generate(
        self,
        website_type: str,
        selected_words: List[str],
        user_answers: Dict[str, Any],
        expectations: str = "",
    ) -> Dict[str, str]:
        """Generate a complete website template."""
        return generate_template(
            website_type=website_type,
            selected_words=selected_words,
            user_answers={str(k): str(v) for k, v in user_answers.items()},
            expectations=expectations,
        )

    def get_supported_types(self) -> List[str]:
        return [
            "e-commerce", "blog", "portfolio", "saas",
            "restaurant", "corporate", "agency", "landing",
        ]

    def get_file_count(self, website_type: str = "saas") -> int:
        return count_template_files(website_type)


def get_template_for_type(
    website_type: str,
    selected_words: List[str],
    user_answers: Dict[str, Any],
    expectations: str = "",
) -> Dict[str, str]:
    """Convenience function — returns file map for a given website type."""
    return generate_template(
        website_type=website_type,
        selected_words=selected_words,
        user_answers={str(k): str(v) for k, v in user_answers.items()},
        expectations=expectations,
    )
