// src/App.js
import React, { useState, useEffect } from 'react';
import './App.css';
import TaxCalculator from './components/TaxCalculator';
import ChatInterface from './components/ChatInterface';
import Sidebar from './components/Sidebar';
import { checkAPIHealth } from './services/api';

function App() {
  const [activeTab, setActiveTab] = useState('calculator');
  const [apiAvailable, setApiAvailable] = useState(false);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    const checkHealth = async () => {
      const available = await checkAPIHealth();
      setApiAvailable(available);
      setLoading(false);
    };
    checkHealth();
  }, []);

  if (loading) {
    return (
      <div className="loading-screen">
        <div className="spinner"></div>
        <p>Checking API Connection...</p>
      </div>
    );
  }

  if (!apiAvailable) {
    return (
      <div className="error-screen">
        <div className="error-content">
          <h1>⚠️ API Connection Error</h1>
          <p>The FastAPI backend is not running.</p>
          <p>Please ensure:</p>
          <ul>
            <li>FastAPI is running: <code>uvicorn main:app --reload</code></li>
            <li>It's accessible at: <code>http://127.0.0.1:8000</code></li>
          </ul>
        </div>
      </div>
    );
  }

  return (
    <div className="app-wrapper">
      <Sidebar activeTab={activeTab} setActiveTab={setActiveTab} />
      
      <main className="main-container">
        <header className="app-header">
          <div className="header-inner">
            <h1>💰 Sri Lankan Income Tax Expert System</h1>
            <p>Intelligent Rule-Based Tax Consultation Platform</p>
          </div>
        </header>

        <section className="content-wrapper">
          {activeTab === 'calculator' && <TaxCalculator />}
          {activeTab === 'chat' && <ChatInterface />}
        </section>
      </main>
    </div>
  );
}

export default App;
