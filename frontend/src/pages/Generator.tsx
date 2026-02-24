import { Cloud, Code2, Cpu, FileCode, HardDrive, Sparkles, Terminal, Zap, Key, CheckCircle } from 'lucide-react';
import { useEffect, useState } from 'react';
import { useNavigate } from 'react-router-dom';
import UploadSection from '../components/UploadSection/UploadSection';
import WordPile from '../components/WordPile/WordPile';
import QuestionCard from '../components/QuestionCard/QuestionCard';
import api from '../services/api';

const FREE_PROVIDERS = [
  {
    id: 'gemini', name: 'Google Gemini', model: 'gemini-1.5-flash',
    badge: '⭐ FREE · Unlimited', badgeColor: 'from-green-500 to-emerald-500',
    borderColor: 'border-emerald-500', bgColor: 'from-emerald-500/20 to-emerald-900/10',
    icon: '🔮', description: 'Gemini 1.5 Flash · Generous free quota · Best default',
    keyLink: 'https://aistudio.google.com/apikey', keyName: 'GEMINI_API_KEY',
  },
  {
    id: 'groq', name: 'Groq', model: 'groq-llama',
    badge: '⚡ FREE · Fastest', badgeColor: 'from-yellow-500 to-orange-500',
    borderColor: 'border-yellow-500', bgColor: 'from-yellow-500/20 to-orange-900/10',
    icon: '⚡', description: 'Llama 3.3 70B · Sub-second latency · Throttled safely',
    keyLink: 'https://console.groq.com/keys', keyName: 'GROQ_API_KEY',
  },
  {
    id: 'together', name: 'Together.ai', model: 'together-qwen',
    badge: '💰 $25 Free Credits', badgeColor: 'from-blue-500 to-indigo-500',
    borderColor: 'border-blue-500', bgColor: 'from-blue-500/20 to-indigo-900/10',
    icon: '🤝', description: 'Qwen2.5 Coder 32B · Best for code · $25 free',
    keyLink: 'https://api.together.xyz/settings/api-keys', keyName: 'TOGETHER_API_KEY',
  },
  {
    id: 'huggingface', name: 'Hugging Face', model: 'huggingface-mistral',
    badge: '🤗 FREE · Open Models', badgeColor: 'from-purple-500 to-pink-500',
    borderColor: 'border-purple-500', bgColor: 'from-purple-500/20 to-pink-900/10',
    icon: '🤗', description: 'Llama 3.1 8B · Open-source · Free inference API',
    keyLink: 'https://huggingface.co/settings/tokens', keyName: 'HUGGINGFACE_API_KEY',
  },
];

const WEBSITE_TYPES = [
  { value: 'e-commerce', label: 'E-commerce', icon: '🛒', color: 'from-cyan-500 to-blue-500' },
  { value: 'blog',       label: 'Blog',       icon: '📝', color: 'from-purple-500 to-pink-500' },
  { value: 'portfolio',  label: 'Portfolio',  icon: '💼', color: 'from-green-500 to-teal-500' },
  { value: 'saas',       label: 'SaaS',       icon: '💻', color: 'from-blue-500 to-indigo-500' },
  { value: 'restaurant', label: 'Restaurant', icon: '🍽️', color: 'from-orange-500 to-red-500' },
  { value: 'corporate',  label: 'Corporate',  icon: '🏢', color: 'from-gray-500 to-slate-500' },
  { value: 'agency',     label: 'Agency',     icon: '🎨', color: 'from-pink-500 to-rose-500' },
  { value: 'landing',    label: 'Landing',    icon: '📱', color: 'from-violet-500 to-purple-500' },
];

const LOCAL_MODELS = [
  { value: 'qwen2.5-coder:7b',     label: 'Qwen 2.5 Coder 7B',     description: 'Best for code (Local)' },
  { value: 'qwen2.5-coder:14b',    label: 'Qwen 2.5 Coder 14B',    description: 'More powerful (Local)' },
  { value: 'llama3.1:8b',          label: 'Llama 3.1 8B',           description: 'General purpose (Local)' },
  { value: 'llama3.2:3b',          label: 'Llama 3.2 3B',           description: 'Fastest local (Local)' },
  { value: 'deepseek-coder-v2:16b',label: 'DeepSeek Coder V2 16B', description: 'Alternative code (Local)' },
  { value: 'codellama:13b',         label: 'Code Llama 13B',         description: 'Coding specialist (Local)' },
];

export default function Generator() {
  const navigate = useNavigate();
  const [websiteType,     setWebsiteType]     = useState('portfolio');
  const [selectedWords,   setSelectedWords]   = useState<string[]>([]);
  const [uploadedFiles,   setUploadedFiles]   = useState<File[]>([]);
  const [model,           setModel]           = useState('gemini-1.5-flash');
  const [selectedProvider,setSelectedProvider]= useState('gemini');
  const [isSubmitting,    setIsSubmitting]    = useState(false);
  const [ollamaStatus,    setOllamaStatus]    = useState<any>(null);
  const [userAnswers,     setUserAnswers]     = useState<Record<string, string>>({});

  useEffect(() => { checkOllamaStatus(); }, []);

  const checkOllamaStatus = async () => {
    try {
      const r = await api.get('/ollama/status');
      setOllamaStatus(r.data);
    } catch { /* offline is fine */ }
  };

  const handleProviderSelect = (p: typeof FREE_PROVIDERS[0]) => {
    setSelectedProvider(p.id);
    setModel(p.model);
  };

  const handleLocalModelSelect = (m: string) => {
    setSelectedProvider('local');
    setModel(m);
  };

  const handleGenerate = async (forceTemplate = false) => {
    if (selectedWords.length === 0) {
      alert('⚠️ Please select at least one feature from the word pile');
      return;
    }

    setIsSubmitting(true);
    const formData = new FormData();
    formData.append('website_type',   websiteType);
    formData.append('selected_words', JSON.stringify(selectedWords));
    formData.append('expectations',   '');
    formData.append('model',          model);
    formData.append('user_answers',   JSON.stringify(userAnswers));
    formData.append('force_template', String(forceTemplate));
    uploadedFiles.forEach(f => formData.append('files', f));

    try {
      const res = await api.post('/generate/start', formData, {
        headers: { 'Content-Type': 'multipart/form-data' },
      });
      navigate(`/results/${res.data.generation_id}`);
    } catch (err: any) {
      alert(`❌ ${err.response?.data?.detail || 'Generation failed'}`);
      setIsSubmitting(false);
    }
  };

  const currentProvider = FREE_PROVIDERS.find(p => p.id === selectedProvider);
  const answeredCount   = Object.values(userAnswers).filter(v => v.trim()).length;

  return (
    <div className="min-h-screen bg-black text-white">
      {/* Animated background */}
      <div className="fixed inset-0 overflow-hidden pointer-events-none">
        <div className="absolute inset-0 bg-gradient-to-br from-cyan-900/20 via-black to-purple-900/20" />
        <div className="absolute top-1/4 left-1/4 w-96 h-96 bg-cyan-500/10 rounded-full blur-3xl animate-pulse" />
        <div className="absolute bottom-1/4 right-1/4 w-96 h-96 bg-purple-500/10 rounded-full blur-3xl animate-pulse delay-1000" />
      </div>

      {/* Header */}
      <header className="relative border-b border-cyan-500/20 backdrop-blur-xl bg-black/50">
        <div className="max-w-7xl mx-auto px-6 py-4 flex items-center justify-between">
          <div className="flex items-center space-x-3">
            <div className="relative">
              <Terminal className="w-8 h-8 text-cyan-400" />
              <div className="absolute inset-0 blur-lg bg-cyan-400/50" />
            </div>
            <div>
              <h1 className="text-xl font-bold bg-gradient-to-r from-cyan-400 to-purple-400 bg-clip-text text-transparent">PROMPTLESS</h1>
              <p className="text-xs text-gray-500">Free AI · Cloud + Local · File-by-File</p>
            </div>
          </div>
          <div className="flex items-center space-x-3">
            {currentProvider && (
              <div className="px-3 py-1 rounded-full border border-cyan-500/30 bg-cyan-500/10 text-xs text-cyan-400">
                {currentProvider.icon} {currentProvider.name} active
              </div>
            )}
            {ollamaStatus?.running && (
              <div className="px-3 py-1 rounded-full border border-green-500/20 bg-green-500/10 text-xs text-green-400">
                ● OLLAMA READY
              </div>
            )}
            {answeredCount > 0 && (
              <div className="px-3 py-1 rounded-full border border-purple-500/30 bg-purple-500/10 text-xs text-purple-400">
                ✏️ {answeredCount} answers ready
              </div>
            )}
          </div>
        </div>
      </header>

      <main className="relative max-w-7xl mx-auto px-6 py-12">
        {/* Hero */}
        <div className="text-center mb-16">
          <div className="inline-flex items-center justify-center p-4 mb-6 rounded-2xl bg-gradient-to-br from-cyan-500/10 to-purple-500/10 border border-cyan-500/20">
            <Code2 className="w-12 h-12 text-cyan-400" />
          </div>
          <h2 className="text-5xl font-bold mb-4">
            <span className="bg-gradient-to-r from-cyan-400 via-blue-400 to-purple-400 bg-clip-text text-transparent">
              Free AI Website Generator
            </span>
          </h2>
          <p className="text-xl text-gray-400 max-w-2xl mx-auto">
            Pick a category → answer a few questions → select features → generate. <br />
            <span className="text-sm text-gray-600">Files are built one-by-one so rate limits are never hit.</span>
          </p>
        </div>

        {/* ── 1. Provider selector ─────────────────────────────────────────── */}
        <div className="mb-12 p-8 rounded-3xl bg-gradient-to-br from-gray-900/50 to-black/50 backdrop-blur-xl border border-cyan-500/20">
          <div className="flex items-center mb-2">
            <Key className="w-6 h-6 text-cyan-400 mr-3" />
            <h3 className="text-2xl font-bold">1. Choose Your Free AI Provider</h3>
          </div>
          <p className="text-gray-500 text-sm mb-6 ml-9">
            All providers are free. The backend auto-falls back if one fails. Files are generated one-at-a-time with automatic pacing.
          </p>
          <div className="grid md:grid-cols-2 xl:grid-cols-4 gap-4 mb-6">
            {FREE_PROVIDERS.map(provider => {
              const sel = selectedProvider === provider.id;
              return (
                <button
                  key={provider.id}
                  onClick={() => handleProviderSelect(provider)}
                  className={`relative p-5 rounded-2xl border-2 text-left transition-all duration-200 hover:scale-[1.02] ${
                    sel ? `${provider.borderColor} bg-gradient-to-br ${provider.bgColor}` : 'border-gray-700 bg-gray-900/50 hover:border-gray-600'
                  }`}
                >
                  {sel && <CheckCircle className="absolute top-3 right-3 w-5 h-5 text-green-400" />}
                  <div className="text-3xl mb-2">{provider.icon}</div>
                  <div className="font-bold text-white mb-1">{provider.name}</div>
                  <div className={`inline-block text-xs font-semibold px-2 py-0.5 rounded-full mb-2 bg-gradient-to-r ${provider.badgeColor} text-white`}>
                    {provider.badge}
                  </div>
                  <p className="text-xs text-gray-400 mb-3">{provider.description}</p>
                  <a
                    href={provider.keyLink} target="_blank" rel="noopener noreferrer"
                    onClick={e => e.stopPropagation()}
                    className="inline-flex items-center text-xs text-cyan-400 hover:text-cyan-300 underline underline-offset-2"
                  >
                    <Key className="w-3 h-3 mr-1" /> Get API key →
                  </a>
                  <div className="mt-2 text-xs font-mono text-gray-600 truncate">{provider.keyName}</div>
                </button>
              );
            })}
          </div>
          <div className="p-4 rounded-xl bg-black/40 border border-cyan-500/10 text-sm text-gray-400">
            <span className="text-cyan-400 font-semibold">📋 Activate key: </span>
            Open <code className="bg-black/60 px-1.5 py-0.5 rounded text-cyan-300 text-xs">backend/.env</code> and paste your key, then restart the backend.
          </div>
        </div>

        {/* ── 2. Website type ──────────────────────────────────────────────── */}
        <div className="mb-12 p-8 rounded-3xl bg-gradient-to-br from-gray-900/50 to-black/50 backdrop-blur-xl border border-cyan-500/20">
          <div className="flex items-center mb-6">
            <Zap className="w-6 h-6 text-cyan-400 mr-3" />
            <h3 className="text-2xl font-bold">2. Select Website Type</h3>
          </div>
          <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
            {WEBSITE_TYPES.map(type => (
              <button
                key={type.value}
                onClick={() => setWebsiteType(type.value)}
                className={`group relative p-6 rounded-2xl border-2 transition-all duration-300 transform hover:scale-105 ${
                  websiteType === type.value
                    ? 'border-cyan-400 bg-gradient-to-br from-cyan-500/20 to-purple-500/20 shadow-lg shadow-cyan-500/20'
                    : 'border-gray-700 bg-gray-900/50 hover:border-gray-600'
                }`}
              >
                <div className="text-4xl mb-3">{type.icon}</div>
                <div className="text-sm font-bold text-white mb-1">{type.label}</div>
                <div className={`h-1 w-full rounded-full bg-gradient-to-r ${type.color} opacity-0 group-hover:opacity-100 transition-opacity`} />
              </button>
            ))}
          </div>
        </div>

        {/* ── 3. Personalisation questions ─────────────────────────────────── */}
        <div className="mb-2 flex items-center ml-1">
          <span className="text-2xl font-bold text-white">3. </span>
          <span className="text-2xl font-bold text-white ml-2">Tell Us About Your Site</span>
        </div>
        <QuestionCard
          websiteType={websiteType}
          answers={userAnswers}
          setAnswers={setUserAnswers}
        />

        {/* ── 4. Feature words ─────────────────────────────────────────────── */}
        <div className="mb-2 flex items-center ml-1">
          <span className="text-2xl font-bold text-white">4. </span>
          <span className="text-2xl font-bold text-white ml-2">Pick Features</span>
        </div>
        <WordPile
          websiteType={websiteType}
          selectedWords={selectedWords}
          setSelectedWords={setSelectedWords}
        />

        {/* ── 5. Upload assets ─────────────────────────────────────────────── */}
        <UploadSection uploadedFiles={uploadedFiles} setUploadedFiles={setUploadedFiles} />

        {/* ── 6. Local Models (optional) ───────────────────────────────────── */}
        <div className="mb-12 p-8 rounded-3xl bg-gradient-to-br from-gray-900/50 to-black/50 backdrop-blur-xl border border-cyan-500/20">
          <div className="flex items-center mb-2">
            <HardDrive className="w-6 h-6 text-gray-400 mr-3" />
            <h3 className="text-xl font-bold text-gray-300">Local Models via Ollama (Optional)</h3>
          </div>
          <p className="text-gray-600 text-sm mb-5 ml-9">
            Requires Ollama running locally (<code className="text-xs bg-gray-800 px-1 rounded">ollama serve</code>). Overrides the cloud provider. Unlimited — no rate limits.
          </p>
          <div className="grid md:grid-cols-2 lg:grid-cols-3 gap-3">
            {LOCAL_MODELS.map(opt => (
              <button
                key={opt.value}
                onClick={() => handleLocalModelSelect(opt.value)}
                className={`p-4 rounded-xl border text-left transition-all ${
                  model === opt.value && selectedProvider === 'local'
                    ? 'border-green-400 bg-green-900/20'
                    : 'border-gray-800 bg-gray-900/30 hover:border-gray-600'
                }`}
              >
                <div className="flex items-center justify-between mb-1">
                  <span className="font-semibold text-sm text-gray-300">{opt.label}</span>
                  <span className="text-xs px-1.5 py-0.5 bg-green-900/50 text-green-400 rounded border border-green-700/50">LOCAL</span>
                </div>
                <p className="text-xs text-gray-600">{opt.description}</p>
              </button>
            ))}
          </div>
          {!ollamaStatus?.running && (
            <div className="mt-4 p-4 bg-yellow-500/10 border border-yellow-500/20 rounded-xl">
              <p className="text-yellow-400 text-sm">
                ⚠️ Ollama not detected. Start with:{' '}
                <code className="bg-black/50 px-2 py-0.5 rounded text-xs">ollama serve</code>
              </p>
            </div>
          )}
        </div>

        {/* Current selection summary */}
        <div className="mb-8 p-4 rounded-2xl bg-gray-900/60 border border-gray-700 flex flex-wrap gap-4 items-center text-sm">
          <div className="flex items-center space-x-2 text-gray-400">
            <Cpu className="w-4 h-4 text-cyan-400" />
            <span>Provider:</span>
            <span className="text-white font-semibold">
              {FREE_PROVIDERS.find(p => p.id === selectedProvider)?.name || (selectedProvider === 'local' ? 'Local (Ollama)' : selectedProvider)}
            </span>
          </div>
          <div className="flex items-center space-x-2 text-gray-400">
            <Code2 className="w-4 h-4 text-purple-400" />
            <span>Model:</span>
            <code className="text-purple-300 text-xs bg-purple-900/30 px-2 py-0.5 rounded">{model}</code>
          </div>
          <div className="flex items-center space-x-2 text-gray-400">
            <Zap className="w-4 h-4 text-yellow-400" />
            <span>Features:</span>
            <span className="text-white font-semibold">{selectedWords.length} selected</span>
          </div>
          <div className="flex items-center space-x-2 text-gray-400">
            <Cloud className="w-4 h-4 text-pink-400" />
            <span>Answers:</span>
            <span className="text-white font-semibold">{answeredCount} / 7</span>
          </div>
        </div>

        {/* Generate buttons */}
        <div className="flex flex-col sm:flex-row gap-4 justify-center mb-12">
          {/* AI Generate */}
          <button
            onClick={() => handleGenerate(false)}
            disabled={isSubmitting || selectedWords.length === 0}
            className="group relative px-10 py-6 rounded-2xl overflow-hidden disabled:opacity-50 disabled:cursor-not-allowed"
          >
            <div className="absolute inset-0 bg-gradient-to-r from-cyan-500 via-blue-500 to-purple-500 opacity-100 group-hover:opacity-90 transition-opacity" />
            <div className="absolute inset-0 bg-gradient-to-r from-cyan-500 via-blue-500 to-purple-500 blur-xl opacity-50" />
            <div className="relative flex items-center text-xl font-bold text-white">
              {isSubmitting ? (
                <>
                  <div className="animate-spin rounded-full h-6 w-6 border-b-2 border-white mr-3" />
                  Generating — file by file…
                </>
              ) : (
                <>
                  <FileCode className="w-6 h-6 mr-3" />
                  Generate with AI
                  <Sparkles className="w-5 h-5 ml-3 group-hover:animate-pulse" />
                </>
              )}
            </div>
          </button>

          {/* Use Template */}
          <button
            onClick={() => handleGenerate(true)}
            disabled={isSubmitting || selectedWords.length === 0}
            className="group relative px-10 py-6 rounded-2xl overflow-hidden border-2 border-amber-500/60 bg-gradient-to-br from-amber-500/10 to-orange-500/10 hover:from-amber-500/20 hover:to-orange-500/20 disabled:opacity-50 disabled:cursor-not-allowed transition-all"
          >
            <div className="relative flex items-center text-xl font-bold text-amber-400">
              <Zap className="w-6 h-6 mr-3" />
              Use Template
              <span className="ml-3 text-sm font-normal text-amber-500/80">~30s · No API key needed</span>
            </div>
          </button>
        </div>

        {/* Provider feature cards */}
        <div className="grid md:grid-cols-4 gap-6">
          {FREE_PROVIDERS.map(provider => (
            <div
              key={provider.id}
              className={`p-5 rounded-2xl border bg-gradient-to-br ${provider.bgColor} ${
                selectedProvider === provider.id ? provider.borderColor : 'border-gray-800'
              } backdrop-blur-xl`}
            >
              <div className="text-2xl mb-2">{provider.icon}</div>
              <h4 className="font-bold text-sm mb-1">{provider.name}</h4>
              <div className={`text-xs font-semibold bg-gradient-to-r ${provider.badgeColor} bg-clip-text text-transparent mb-1`}>
                {provider.badge}
              </div>
              <p className="text-xs text-gray-500">{provider.description}</p>
            </div>
          ))}
        </div>
      </main>

      {/* Footer */}
      <footer className="relative border-t border-cyan-500/20 backdrop-blur-xl bg-black/50 mt-24">
        <div className="max-w-7xl mx-auto px-6 py-8 grid md:grid-cols-3 gap-8">
          <div>
            <h4 className="font-bold text-lg mb-4 text-cyan-400">Promptless</h4>
            <p className="text-sm text-gray-400">Free AI website generator. Cloud APIs + Local models. File-by-file generation.</p>
          </div>
          <div>
            <h4 className="font-bold text-lg mb-4 text-cyan-400">How it works</h4>
            <ul className="space-y-2 text-sm text-gray-400">
              <li>1. Pick provider & category</li>
              <li>2. Answer personalisation questions</li>
              <li>3. Select feature words</li>
              <li>4. Generate — one file at a time</li>
            </ul>
          </div>
          <div>
            <h4 className="font-bold text-lg mb-4 text-cyan-400">Features</h4>
            <ul className="space-y-2 text-sm text-gray-400">
              <li>• Multi-page full-stack websites</li>
              <li>• Personalised real content</li>
              <li>• Auto rate-limit pacing</li>
              <li>• Local + Cloud hybrid</li>
            </ul>
          </div>
        </div>
        <div className="border-t border-gray-800 py-6 text-center text-sm text-gray-500">
          Built with ❤️ · MIT License
        </div>
      </footer>
    </div>
  );
}
