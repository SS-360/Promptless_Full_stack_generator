import { useEffect, useState } from 'react';
import { MessageSquare, ChevronRight, CheckCircle2, Loader2 } from 'lucide-react';
import api from '../../services/api';

interface Question {
  id: string;
  question: string;
  placeholder: string;
  type: 'text' | 'textarea';
}

interface Props {
  websiteType: string;
  answers: Record<string, string>;
  setAnswers: (a: Record<string, string>) => void;
}

export default function QuestionCard({ websiteType, answers, setAnswers }: Props) {
  const [questions, setQuestions] = useState<Question[]>([]);
  const [loading, setLoading]     = useState(false);
  const [activeIdx, setActiveIdx] = useState(0);

  // Reload questions whenever the website type changes
  useEffect(() => {
    setAnswers({});
    setActiveIdx(0);
    fetchQuestions();
  }, [websiteType]);

  const fetchQuestions = async () => {
    setLoading(true);
    try {
      const res = await api.get(`/wordpile/questions/${websiteType}`);
      setQuestions(res.data.questions || []);
    } catch {
      setQuestions([]);
    } finally {
      setLoading(false);
    }
  };

  const handleChange = (id: string, value: string) => {
    setAnswers({ ...answers, [id]: value });
  };

  const answeredCount = questions.filter(q => (answers[q.id] || '').trim()).length;
  const progress      = questions.length ? Math.round((answeredCount / questions.length) * 100) : 0;

  if (loading) {
    return (
      <div className="mb-12 p-8 rounded-3xl bg-gradient-to-br from-gray-900/50 to-black/50 backdrop-blur-xl border border-purple-500/20 flex items-center justify-center h-48">
        <Loader2 className="w-8 h-8 text-purple-400 animate-spin mr-3" />
        <span className="text-gray-400">Loading questions…</span>
      </div>
    );
  }

  if (!questions.length) return null;

  const active = questions[activeIdx];

  return (
    <div className="mb-12 rounded-3xl bg-gradient-to-br from-gray-900/50 to-black/50 backdrop-blur-xl border border-purple-500/20 overflow-hidden">
      {/* Header */}
      <div className="p-6 border-b border-purple-500/10">
        <div className="flex items-center justify-between mb-3">
          <div className="flex items-center">
            <MessageSquare className="w-6 h-6 text-purple-400 mr-3" />
            <h3 className="text-2xl font-bold">Tell Us About Your Project</h3>
          </div>
          <span className="text-sm text-gray-500 tabular-nums">
            {answeredCount} / {questions.length} answered
          </span>
        </div>

        {/* Progress bar */}
        <div className="h-1.5 w-full bg-gray-800 rounded-full overflow-hidden">
          <div
            className="h-full bg-gradient-to-r from-purple-500 to-pink-500 transition-all duration-500 rounded-full"
            style={{ width: `${progress}%` }}
          />
        </div>
      </div>

      <div className="flex min-h-[360px]">
        {/* Left: question list */}
        <div className="w-56 shrink-0 border-r border-purple-500/10 p-4 space-y-1">
          {questions.map((q, i) => {
            const answered = (answers[q.id] || '').trim().length > 0;
            const isActive = i === activeIdx;
            return (
              <button
                key={q.id}
                onClick={() => setActiveIdx(i)}
                className={`w-full text-left px-3 py-2.5 rounded-xl text-sm transition-all flex items-center gap-2 ${
                  isActive
                    ? 'bg-purple-500/20 text-purple-300 border border-purple-500/30'
                    : 'text-gray-500 hover:text-gray-300 hover:bg-gray-800/50'
                }`}
              >
                {answered ? (
                  <CheckCircle2 className="w-4 h-4 text-green-400 shrink-0" />
                ) : (
                  <span className={`w-5 h-5 text-xs flex items-center justify-center rounded-full border shrink-0 ${
                    isActive ? 'border-purple-400 text-purple-400' : 'border-gray-700 text-gray-600'
                  }`}>
                    {i + 1}
                  </span>
                )}
                <span className="truncate leading-tight">{q.question.split('?')[0]}</span>
              </button>
            );
          })}
        </div>

        {/* Right: active question */}
        <div className="flex-1 p-8 flex flex-col">
          <div className="mb-2 text-xs font-semibold text-purple-400 uppercase tracking-widest">
            Question {activeIdx + 1} of {questions.length}
          </div>
          <h4 className="text-xl font-bold text-white mb-6 leading-snug">
            {active.question}
          </h4>

          {active.type === 'textarea' ? (
            <textarea
              rows={5}
              value={answers[active.id] || ''}
              onChange={e => handleChange(active.id, e.target.value)}
              placeholder={active.placeholder}
              className="w-full bg-gray-900/70 border border-gray-700 focus:border-purple-500 rounded-xl px-4 py-3 text-white placeholder-gray-600 resize-none outline-none transition text-sm"
            />
          ) : (
            <input
              type="text"
              value={answers[active.id] || ''}
              onChange={e => handleChange(active.id, e.target.value)}
              placeholder={active.placeholder}
              className="w-full bg-gray-900/70 border border-gray-700 focus:border-purple-500 rounded-xl px-4 py-3 text-white placeholder-gray-600 outline-none transition text-sm"
            />
          )}

          {/* Navigation */}
          <div className="flex justify-between items-center mt-auto pt-6">
            <button
              onClick={() => setActiveIdx(i => Math.max(0, i - 1))}
              disabled={activeIdx === 0}
              className="px-4 py-2 rounded-xl text-sm text-gray-500 hover:text-gray-300 disabled:opacity-30 transition"
            >
              ← Previous
            </button>

            {activeIdx < questions.length - 1 ? (
              <button
                onClick={() => setActiveIdx(i => i + 1)}
                className="flex items-center gap-2 px-5 py-2.5 rounded-xl bg-purple-600 hover:bg-purple-500 text-white text-sm font-semibold transition"
              >
                Next <ChevronRight className="w-4 h-4" />
              </button>
            ) : (
              <div className="flex items-center gap-2 px-5 py-2.5 rounded-xl bg-green-600/20 border border-green-500/30 text-green-400 text-sm font-semibold">
                <CheckCircle2 className="w-4 h-4" />
                {answeredCount === questions.length ? 'All done!' : 'Answers saved'}
              </div>
            )}
          </div>
        </div>
      </div>

      {/* Bottom strip: all answered pill summary */}
      {answeredCount > 0 && (
        <div className="px-6 py-3 border-t border-purple-500/10 flex flex-wrap gap-2">
          {questions.filter(q => (answers[q.id] || '').trim()).map(q => (
            <span
              key={q.id}
              onClick={() => setActiveIdx(questions.indexOf(q))}
              className="cursor-pointer text-xs px-3 py-1 rounded-full bg-purple-500/10 border border-purple-500/20 text-purple-300 hover:bg-purple-500/20 transition"
            >
              ✓ {q.question.split('?')[0]}
            </span>
          ))}
        </div>
      )}
    </div>
  );
}
