import React, { useState, useEffect } from 'react';
import { FiGrid, FiMessageSquare, FiBookOpen, FiSettings } from 'react-icons/fi';
import './Sidebar.css';
import { getTaxRules, getFAQs } from '../services/api';

function Sidebar({ activeTab, setActiveTab }) {
  const [showTaxRules, setShowTaxRules] = useState(false);
  const [taxRules, setTaxRules] = useState(null);
  const [faqs, setFaqs] = useState(null);
  const [loading, setLoading] = useState(false);

  const loadTaxRules = async () => {
    if (showTaxRules) {
      setShowTaxRules(false);
      return;
    }
    
    setLoading(true);
    try {
      const data = await getTaxRules();
      setTaxRules(data);
      setShowTaxRules(true);
    } catch (error) {
      console.error('Error loading tax rules:', error);
    } finally {
      setLoading(false);
    }
  };

  const loadFAQs = async () => {
    if (faqs) {
      setFaqs(null);
      return;
    }
    
    setLoading(true);
    try {
      const data = await getFAQs();
      setFaqs(data);
    } catch (error) {
      console.error('Error loading FAQs:', error);
    } finally {
      setLoading(false);
    }
  };

  return (
    <aside className="sidebar">
      <div className="sidebar-header">
        <h2>🏛️ Tax Portal</h2>
      </div>

      <nav className="sidebar-nav">
        <button
          className={`nav-item ${activeTab === 'calculator' ? 'active' : ''}`}
          onClick={() => setActiveTab('calculator')}
        >
          <FiGrid /> Tax Calculator
        </button>

        <button
          className={`nav-item ${activeTab === 'chat' ? 'active' : ''}`}
          onClick={() => setActiveTab('chat')}
        >
          <FiMessageSquare /> Tax Consultant
        </button>
      </nav>

      <div className="sidebar-content">
        <h3>📚 Resources</h3>

        <button className="resource-btn" onClick={loadTaxRules}>
          {loading ? '⏳ Loading...' : '📋 Tax Rules'}
        </button>

        {showTaxRules && taxRules && (
          <div className="info-panel">
            <h4>Current Tax Rules (YA {taxRules.year})</h4>
            
            <div className="info-section">
              <strong>Tax-Free Relief:</strong>
              <p>Rs. {taxRules.tax_free_relief.amount.toLocaleString()}</p>
            </div>

            <div className="info-section">
              <strong>Tax Slabs:</strong>
              {taxRules.tax_slabs.map((slab, idx) => (
                <div key={idx} className="slab">
                  {slab.slab}: <strong>{slab.rate}</strong>
                </div>
              ))}
            </div>
          </div>
        )}

        <button className="resource-btn" onClick={loadFAQs}>
          {loading ? '⏳ Loading...' : '❓ FAQs'}
        </button>

        {faqs && (
          <div className="info-panel">
            <h4>Frequently Asked Questions</h4>
            {faqs.faqs.slice(0, 3).map((faq, idx) => (
              <div key={idx} className="faq-item">
                <strong>Q: {faq.question}</strong>
                <p>A: {faq.answer}</p>
              </div>
            ))}
          </div>
        )}
      </div>

      <div className="sidebar-footer">
        <p>Version 2.0</p>
        <small>Powered by Expert System</small>
      </div>
    </aside>
  );
}

export default Sidebar;
