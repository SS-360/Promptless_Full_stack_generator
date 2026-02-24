import React, { useEffect, useState } from 'react';
import { useParams, Link } from 'react-router-dom';
import { Download, CheckCircle, AlertCircle, Loader, ArrowLeft, Terminal } from 'lucide-react';
import api from '../services/api';

export default function Results() {
  const { id } = useParams<{ id: string }>();
  const [status, setStatus] = useState<any>(null);

  useEffect(() => {
    if (!id) return;

    const pollStatus = async () => {
      try {
        const response = await api.get(`/generate/${id}/status`);
        setStatus(response.data);
      } catch (error) {
        console.error('Failed to fetch status:', error);
      }
    };

    pollStatus();
    const interval = setInterval(pollStatus, 3000);

    return () => clearInterval(interval);
  }, [id]);

  const handleDownload = async () => {
    if (!id) return;
    
    try {
      const response = await api.get(`/generate/${id}/download`, {
        responseType: 'blob'
      });
      
      const url = window.URL.createObjectURL(new Blob([response.data]));
      const link = document.createElement('a');
      link.href = url;
      link.setAttribute('download', `${id}.zip`);
      document.body.appendChild(link);
      link.click();
      link.remove();
    } catch (error) {
      alert('Failed to download. Please try again.');
    }
  };

  const isProcessing = status?.status === 'processing' || status?.status === 'pending';
  const isCompleted = status?.status === 'completed';
  const isFailed = status?.status === 'failed';

  return (
    <div className="min-h-screen bg-black text-white">
      {/* Animated Background */}
      <div className="fixed inset-0 overflow-hidden pointer-events-none">
        <div className="absolute inset-0 bg-gradient-to-br from-cyan-900/20 via-black to-purple-900/20"></div>
        <div className="absolute top-1/4 left-1/4 w-96 h-96 bg-cyan-500/10 rounded-full blur-3xl animate-pulse"></div>
        <div className="absolute bottom-1/4 right-1/4 w-96 h-96 bg-purple-500/10 rounded-full blur-3xl animate-pulse delay-1000"></div>
      </div>

      {/* Header */}
      <header className="relative border-b border-cyan-500/20 backdrop-blur-xl bg-black/50">
        <div className="max-w-7xl mx-auto px-6 py-4">
          <div className="flex items-center justify-between">
            <Link to="/" className="flex items-center space-x-3 hover:opacity-80 transition-opacity">
              <Terminal className="w-8 h-8 text-cyan-400" />
              <div>
                <h1 className="text-xl font-bold bg-gradient-to-r from-cyan-400 to-purple-400 bg-clip-text text-transparent">
                  PROMPTLESS
                </h1>
                <p className="text-xs text-gray-500">Full-Stack Generator</p>
              </div>
            </Link>
            <Link
              to="/"
              className="flex items-center space-x-2 px-4 py-2 rounded-xl bg-gray-900 hover:bg-gray-800 border border-gray-700 hover:border-cyan-500/50 transition-all"
            >
              <ArrowLeft className="w-4 h-4" />
              <span className="text-sm">Back to Generator</span>
            </Link>
          </div>
        </div>
      </header>

      {/* Main Content */}
      <main className="relative max-w-4xl mx-auto px-6 py-12">
        {!status ? (
          <div className="text-center py-20">
            <Loader className="w-16 h-16 animate-spin text-cyan-400 mx-auto mb-6" />
            <p className="text-xl text-gray-400">Loading generation status...</p>
          </div>
        ) : (
          <div className="p-12 rounded-3xl bg-gradient-to-br from-gray-900/50 to-black/50 backdrop-blur-xl border border-cyan-500/20">
            
            {isProcessing && (
              <>
                <div className="text-center mb-12">
                  <div className="relative inline-block mb-8">
                    <Loader className="w-20 h-20 animate-spin text-cyan-400" />
                    <div className="absolute inset-0 blur-2xl bg-cyan-400/50 animate-pulse"></div>
                  </div>
                  <h1 className="text-4xl font-bold mb-4 bg-gradient-to-r from-cyan-400 to-purple-400 bg-clip-text text-transparent">
                    Generating Your Website
                  </h1>
                  <p className="text-xl text-gray-400">
                    {status.current_step}
                  </p>
                </div>

                {/* Progress Bar */}
                <div className="space-y-6 mb-12">
                  <div className="relative">
                    <div className="flex mb-3 items-center justify-between">
                      <span className="text-sm font-semibold text-cyan-400">Progress</span>
                      <span className="text-sm font-semibold text-cyan-400">{status.progress}%</span>
                    </div>
                    <div className="overflow-hidden h-3 rounded-full bg-gray-800">
                      <div
                        style={{ width: `${status.progress}%` }}
                        className="h-full bg-gradient-to-r from-cyan-500 via-blue-500 to-purple-500 transition-all duration-500 relative"
                      >
                        <div className="absolute inset-0 bg-gradient-to-r from-cyan-500 via-blue-500 to-purple-500 blur-lg opacity-50"></div>
                      </div>
                    </div>
                  </div>

                  {/* Stats Grid */}
                  <div className="grid grid-cols-2 gap-4 mt-8">
                    <div className="p-6 rounded-2xl bg-cyan-500/10 border border-cyan-500/20">
                      <p className="text-sm text-gray-400 mb-2">Files Created</p>
                      <p className="text-3xl font-bold text-cyan-400">{status.files_created}</p>
                    </div>
                    <div className="p-6 rounded-2xl bg-purple-500/10 border border-purple-500/20">
                      <p className="text-sm text-gray-400 mb-2">Time Remaining</p>
                      <p className="text-3xl font-bold text-purple-400">{status.estimated_remaining}s</p>
                    </div>
                  </div>
                </div>
              </>
            )}

            {isCompleted && (
              <>
                <div className="text-center mb-12">
                  <div className="relative inline-block mb-8">
                    <CheckCircle className="w-24 h-24 text-green-400" />
                    <div className="absolute inset-0 blur-2xl bg-green-400/50 animate-pulse"></div>
                  </div>
                  <h1 className="text-4xl font-bold mb-4">
                    <span className="bg-gradient-to-r from-green-400 to-cyan-400 bg-clip-text text-transparent">
                      Website Generated Successfully!
                    </span>
                  </h1>
                  <p className="text-xl text-gray-400 mb-8">
                    Your complete full-stack website is ready to download
                  </p>

                  <button
                    onClick={handleDownload}
                    className="group relative px-12 py-6 rounded-2xl overflow-hidden"
                  >
                    <div className="absolute inset-0 bg-gradient-to-r from-green-500 via-cyan-500 to-blue-500"></div>
                    <div className="absolute inset-0 bg-gradient-to-r from-green-500 via-cyan-500 to-blue-500 blur-xl opacity-50"></div>
                    <span className="relative flex items-center text-xl font-bold text-white">
                      <Download className="w-6 h-6 mr-3" />
                      Download Website Package
                    </span>
                  </button>
                </div>

                {/* Feature Grid */}
                <div className="grid grid-cols-3 gap-4 mb-12">
                  <div className="p-6 rounded-2xl bg-gradient-to-br from-green-500/10 to-cyan-500/10 border border-green-500/20 text-center">
                    <p className="text-4xl mb-3">📦</p>
                    <p className="font-bold text-lg text-green-400">{status.files_created}+ Files</p>
                    <p className="text-sm text-gray-500">Complete project</p>
                  </div>
                  <div className="p-6 rounded-2xl bg-gradient-to-br from-cyan-500/10 to-blue-500/10 border border-cyan-500/20 text-center">
                    <p className="text-4xl mb-3">⚡</p>
                    <p className="font-bold text-lg text-cyan-400">Production Ready</p>
                    <p className="text-sm text-gray-500">Deploy instantly</p>
                  </div>
                  <div className="p-6 rounded-2xl bg-gradient-to-br from-blue-500/10 to-purple-500/10 border border-blue-500/20 text-center">
                    <p className="text-4xl mb-3">🚀</p>
                    <p className="font-bold text-lg text-purple-400">Unique Design</p>
                    <p className="text-sm text-gray-500">No templates</p>
                  </div>
                </div>

                {/* Next Steps */}
                <div className="p-8 bg-gray-900/50 rounded-2xl border border-cyan-500/20">
                  <h3 className="font-bold text-xl mb-4 text-cyan-400">Next Steps:</h3>
                  <ol className="space-y-3 text-gray-300">
                    <li className="flex items-start">
                      <span className="text-cyan-400 font-bold mr-3">1.</span>
                      <span>Extract the ZIP file to your project directory</span>
                    </li>
                    <li className="flex items-start">
                      <span className="text-cyan-400 font-bold mr-3">2.</span>
                      <span>Run <code className="px-2 py-1 bg-black rounded text-cyan-400">npm install</code> in the frontend folder</span>
                    </li>
                    <li className="flex items-start">
                      <span className="text-cyan-400 font-bold mr-3">3.</span>
                      <span>Run <code className="px-2 py-1 bg-black rounded text-cyan-400">pip install -r requirements.txt</code> in backend</span>
                    </li>
                    <li className="flex items-start">
                      <span className="text-cyan-400 font-bold mr-3">4.</span>
                      <span>Deploy to Vercel, Netlify, or Railway</span>
                    </li>
                  </ol>
                </div>
              </>
            )}

            {isFailed && (
              <>
                <div className="text-center">
                  <div className="relative inline-block mb-8">
                    <AlertCircle className="w-24 h-24 text-red-400" />
                    <div className="absolute inset-0 blur-2xl bg-red-400/50 animate-pulse"></div>
                  </div>
                  <h1 className="text-4xl font-bold mb-4 text-red-400">
                    Generation Failed
                  </h1>
                  <p className="text-xl text-gray-400 mb-8">
                    {status.error_message || 'Something went wrong. Please try again.'}
                  </p>
                  <Link
                    to="/"
                    className="inline-flex items-center px-8 py-4 rounded-xl bg-gradient-to-r from-red-500 to-orange-500 hover:from-red-600 hover:to-orange-600 font-bold transition-all"
                  >
                    <ArrowLeft className="w-5 h-5 mr-2" />
                    Try Again
                  </Link>
                </div>
              </>
            )}
          </div>
        )}
      </main>
    </div>
  );
}
