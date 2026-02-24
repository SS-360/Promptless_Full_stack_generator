import React, { useRef } from 'react';
import { Upload, X, File } from 'lucide-react';

interface Props {
  uploadedFiles: File[];
  setUploadedFiles: (files: File[]) => void;
}

export default function UploadSection({ uploadedFiles, setUploadedFiles }: Props) {
  const fileInputRef = useRef<HTMLInputElement>(null);

  const handleFileSelect = (e: React.ChangeEvent<HTMLInputElement>) => {
    if (e.target.files) {
      const newFiles = Array.from(e.target.files);
      setUploadedFiles([...uploadedFiles, ...newFiles]);
    }
  };

  const removeFile = (index: number) => {
    setUploadedFiles(uploadedFiles.filter((_, i) => i !== index));
  };

  const formatFileSize = (bytes: number) => {
    if (bytes < 1024) return bytes + ' B';
    if (bytes < 1024 * 1024) return (bytes / 1024).toFixed(1) + ' KB';
    return (bytes / (1024 * 1024)).toFixed(1) + ' MB';
  };

  return (
    <div className="mb-12 p-8 rounded-3xl bg-gradient-to-br from-gray-900/50 to-black/50 backdrop-blur-xl border border-cyan-500/20">
      <div className="flex items-center mb-6">
        <Upload className="w-6 h-6 text-cyan-400 mr-3" />
        <h3 className="text-2xl font-bold">Upload Assets (Optional)</h3>
      </div>

      <div
        onClick={() => fileInputRef.current?.click()}
        className="group relative border-2 border-dashed border-gray-700 rounded-2xl p-12 text-center cursor-pointer hover:border-cyan-500 transition-all overflow-hidden"
      >
        {/* Hover glow effect */}
        <div className="absolute inset-0 bg-gradient-to-r from-cyan-500/0 to-purple-500/0 group-hover:from-cyan-500/5 group-hover:to-purple-500/5 transition-all"></div>
        
        {/* Content */}
        <div className="relative">
          <div className="w-16 h-16 mx-auto mb-4 rounded-2xl bg-gray-800 flex items-center justify-center group-hover:bg-cyan-500/10 transition-all">
            <Upload className="w-8 h-8 text-gray-600 group-hover:text-cyan-400 transition-colors" />
          </div>
          <p className="text-gray-400 font-medium mb-2 group-hover:text-gray-300 transition-colors">
            Click to upload files
          </p>
          <p className="text-sm text-gray-600">
            Logo, images, content, database schemas, etc.
          </p>
        </div>
      </div>

      <input
        ref={fileInputRef}
        type="file"
        multiple
        onChange={handleFileSelect}
        className="hidden"
      />

      {uploadedFiles.length > 0 && (
        <div className="mt-6 space-y-2">
          {uploadedFiles.map((file, index) => (
            <div
              key={index}
              className="group flex items-center justify-between p-4 bg-gray-900 rounded-xl border border-gray-800 hover:border-cyan-500/50 transition-all"
            >
              <div className="flex items-center flex-1 min-w-0">
                <div className="w-10 h-10 rounded-lg bg-cyan-500/10 flex items-center justify-center mr-3">
                  <File className="w-5 h-5 text-cyan-400" />
                </div>
                <div className="flex-1 min-w-0">
                  <p className="text-sm font-medium text-gray-300 truncate">
                    {file.name}
                  </p>
                  <p className="text-xs text-gray-600">
                    {formatFileSize(file.size)}
                  </p>
                </div>
              </div>
              <button
                onClick={() => removeFile(index)}
                className="ml-4 p-2 text-red-500 hover:bg-red-500/10 rounded-lg transition-colors"
              >
                <X className="w-4 h-4" />
              </button>
            </div>
          ))}
        </div>
      )}
    </div>
  );
}
