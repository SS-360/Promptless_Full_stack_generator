import React, { useEffect, useState } from 'react';
import { Shuffle, Sparkles } from 'lucide-react';
import api from '../../services/api';

interface Props {
  websiteType: string;
  selectedWords: string[];
  setSelectedWords: (words: string[]) => void;
}

export default function WordPile({ websiteType, selectedWords, setSelectedWords }: Props) {
  const [words, setWords] = useState<string[]>([]);
  const [isLoading, setIsLoading] = useState(false);

  useEffect(() => {
    loadWords();
  }, [websiteType]);

  const loadWords = async () => {
    setIsLoading(true);
    try {
      const response = await api.post('/wordpile/generate', {
        website_type: websiteType,
        previous_selections: selectedWords
      });
      setWords(response.data.words);
    } catch (error) {
      console.error('Failed to load words:', error);
    } finally {
      setIsLoading(false);
    }
  };

  const handleWordClick = async (word: string) => {
    if (selectedWords.includes(word)) {
      setSelectedWords(selectedWords.filter(w => w !== word));
    } else {
      const newSelected = [...selectedWords, word];
      setSelectedWords(newSelected);
      
      try {
        const response = await api.post('/wordpile/shuffle', {
          website_type: websiteType,
          selected_word: word,
          previous_selections: newSelected
        });
        setWords(response.data.words);
      } catch (error) {
        console.error('Failed to shuffle words:', error);
      }
    }
  };

  const handleShuffle = () => {
    loadWords();
  };

  return (
    <div className="mb-12 p-8 rounded-3xl bg-gradient-to-br from-gray-900/50 to-black/50 backdrop-blur-xl border border-cyan-500/20">
      <div className="flex items-center justify-between mb-6">
        <div className="flex items-center">
          <Sparkles className="w-6 h-6 text-cyan-400 mr-3" />
          <h3 className="text-2xl font-bold">AI Feature Selection</h3>
        </div>
        <button
          onClick={handleShuffle}
          disabled={isLoading}
          className="group p-3 rounded-xl bg-gradient-to-r from-cyan-500 to-blue-500 hover:from-cyan-600 hover:to-blue-600 transition-all transform hover:scale-105 disabled:opacity-50"
          title="Shuffle words"
        >
          <Shuffle className={`w-5 h-5 text-white ${isLoading ? 'animate-spin' : ''}`} />
        </button>
      </div>

      {/* Selected Words */}
      {selectedWords.length > 0 && (
        <div className="mb-6">
          <p className="text-sm font-medium text-gray-400 mb-3 flex items-center">
            <span className="w-2 h-2 bg-cyan-400 rounded-full mr-2 animate-pulse"></span>
            Selected Features ({selectedWords.length})
          </p>
          <div className="flex flex-wrap gap-2">
            {selectedWords.map(word => (
              <button
                key={word}
                onClick={() => handleWordClick(word)}
                className="group relative px-4 py-2 rounded-xl font-medium overflow-hidden"
              >
                {/* Animated background */}
                <div className="absolute inset-0 bg-gradient-to-r from-cyan-500 to-purple-500"></div>
                <div className="absolute inset-0 bg-gradient-to-r from-cyan-500 to-purple-500 blur-lg opacity-50"></div>
                
                {/* Content */}
                <span className="relative text-white flex items-center">
                  {word}
                  <span className="ml-2 text-xs opacity-70">×</span>
                </span>
              </button>
            ))}
          </div>
        </div>
      )}

      {/* Word Grid */}
      <div className="grid grid-cols-2 sm:grid-cols-3 md:grid-cols-4 gap-3">
        {isLoading ? (
          Array.from({ length: 12 }).map((_, i) => (
            <div
              key={i}
              className="h-14 bg-gray-800 rounded-xl animate-pulse"
            ></div>
          ))
        ) : (
          words.map(word => (
            <button
              key={word}
              onClick={() => handleWordClick(word)}
              className={`group relative px-4 py-3 rounded-xl font-medium transition-all transform hover:scale-105 ${
                selectedWords.includes(word)
                  ? 'bg-gradient-to-r from-cyan-500 to-purple-500 text-white shadow-lg shadow-cyan-500/20'
                  : 'bg-gray-800 border-2 border-gray-700 hover:border-cyan-500 text-gray-300 hover:text-white'
              }`}
            >
              {!selectedWords.includes(word) && (
                <div className="absolute inset-0 rounded-xl bg-gradient-to-r from-cyan-500/0 to-purple-500/0 group-hover:from-cyan-500/10 group-hover:to-purple-500/10 transition-all"></div>
              )}
              <span className="relative">{word}</span>
            </button>
          ))
        )}
      </div>

      <p className="text-sm text-gray-500 mt-4 text-center flex items-center justify-center">
        <span className="w-1 h-1 bg-cyan-400 rounded-full mr-2"></span>
        Click features to build your website. AI suggests related features automatically.
      </p>
    </div>
  );
}
