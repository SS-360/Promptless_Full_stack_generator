import React from 'react';
import { BrowserRouter, Routes, Route } from 'react-router-dom';
import Generator from './pages/Generator';
import Results from './pages/Results';

function App() {
  return (
    <BrowserRouter>
      <div className="min-h-screen bg-black">
        <Routes>
          <Route path="/" element={<Generator />} />
          <Route path="/results/:id" element={<Results />} />
        </Routes>
      </div>
    </BrowserRouter>
  );
}

export default App;
