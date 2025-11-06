// src/components/TaxCalculator.js
import React, { useState } from 'react';
import { FiDollarSign, FiPlay, FiRefreshCw } from 'react-icons/fi';
import './TaxCalculator.css';
import { calculateTax, getExplanation } from '../services/api';
import TaxResult from './TaxResult';

function TaxCalculator() {
  const [income, setIncome] = useState('');
  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');
  const [showExplanation, setShowExplanation] = useState(false);
  const [explanation, setExplanation] = useState('');

  const handleCalculate = async () => {
    setError('');
    
    if (!income || isNaN(income) || parseFloat(income) < 0) {
      setError('Please enter a valid income amount');
      return;
    }

    setLoading(true);
    try {
      const data = await calculateTax(parseFloat(income));
      if (data.status === 'success') {
        setResult(data.data);
        setShowExplanation(false);
      } else {
        setError(data.detail || 'Calculation failed');
      }
    } catch (err) {
      setError(err.detail || 'Error calculating tax. Please try again.');
    } finally {
      setLoading(false);
    }
  };

  const handleGetExplanation = async () => {
    setLoading(true);
    try {
      const data = await getExplanation(result, 'Please explain how my tax was calculated');
      setExplanation(data.explanation);
      setShowExplanation(true);
    } catch (err) {
      setError('Error getting explanation');
    } finally {
      setLoading(false);
    }
  };

  const handleReset = () => {
    setIncome('');
    setResult(null);
    setError('');
    setShowExplanation(false);
    setExplanation('');
  };

  const handleInputChange = (e) => {
    const value = e.target.value;
    if (value === '' || !isNaN(value)) {
      setIncome(value);
    }
  };

  return (
    <div className="calculator-wrapper">
      {!result ? (
        <div className="calculator-card">
          <div className="card-header">
            <h2>🧮 Tax Calculator</h2>
            <p>Enter your annual income to calculate your tax liability</p>
          </div>

          <div className="card-content">
            <div className="input-section">
              <label htmlFor="income">Annual Income (LKR)</label>
              <div className="input-box">
                <FiDollarSign className="input-icon" />
                <input
                  id="income"
                  type="number"
                  placeholder="e.g., 3000000"
                  value={income}
                  onChange={handleInputChange}
                  onKeyPress={(e) => e.key === 'Enter' && handleCalculate()}
                  disabled={loading}
                />
              </div>
              <small className="input-hint">Enter your gross annual income in Sri Lankan Rupees</small>
            </div>

            {error && <div className="error-message">{error}</div>}

            <button
              className="btn btn-primary btn-large"
              onClick={handleCalculate}
              disabled={loading || !income}
            >
              {loading ? (
                <>
                  <span className="spinner-small"></span> Calculating...
                </>
              ) : (
                <>
                  <FiPlay /> Calculate Tax
                </>
              )}
            </button>
          </div>
        </div>
      ) : (
        <div className="result-wrapper">
          <TaxResult result={result} />

          <div className="action-row">
            <button
              className="btn btn-secondary"
              onClick={handleGetExplanation}
              disabled={loading}
            >
              {loading ? '⏳ Loading...' : '📖 Get Explanation'}
            </button>

            <button className="btn btn-outline" onClick={handleReset}>
              <FiRefreshCw /> Calculate Again
            </button>
          </div>

          {showExplanation && (
            <div className="explanation-card">
              <h3>📖 Detailed Explanation</h3>
              <div className="explanation-text">
                {explanation}
              </div>
            </div>
          )}
        </div>
      )}
    </div>
  );
}

export default TaxCalculator;
