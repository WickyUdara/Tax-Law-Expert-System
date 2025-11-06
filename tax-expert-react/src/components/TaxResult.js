// src/components/TaxResult.js
import React from 'react';
import './TaxResult.css';

function TaxResult({ result }) {
  if (!result) return null;

  const formatCurrency = (num) => {
    return `Rs. ${num.toLocaleString('en-IN', { maximumFractionDigits: 0 })}`;
  };

  return (
    <div className="tax-result-card">
      <div className="result-header">
        <h3>✅ Tax Calculation Result</h3>
        <p>Your tax liability for Year of Assessment 2024/2025</p>
      </div>

      <div className="metrics-container">
        <div className="metric">
          <div className="metric-label">Gross Income</div>
          <div className="metric-value">
            {formatCurrency(result.gross_income)}
          </div>
        </div>

        <div className="metric">
          <div className="metric-label">Tax-Free Relief</div>
          <div className="metric-value secondary">
            {formatCurrency(result.tax_free_relief)}
          </div>
        </div>

        <div className="metric">
          <div className="metric-label">Taxable Income</div>
          <div className="metric-value secondary">
            {formatCurrency(result.taxable_income)}
          </div>
        </div>

        <div className="metric primary">
          <div className="metric-label">Tax Payable</div>
          <div className="metric-value">
            {formatCurrency(result.tax_payable)}
          </div>
          <div className="metric-rate">
            {result.effective_tax_rate.toFixed(2)}% Effective Rate
          </div>
        </div>
      </div>

      {result.calculation_steps && result.calculation_steps.length > 0 && (
        <div className="breakdown-section">
          <h4>📊 Tax Calculation Breakdown</h4>
          <div className="steps-container">
            {result.calculation_steps.map((step, idx) => (
              <div key={idx} className="step-card">
                <div className="step-header">
                  <span className="step-number">{idx + 1}</span>
                  <span className="step-slab">{step.slab}</span>
                </div>
                <div className="step-calculation">
                  <div className="calc-part">
                    <span className="label">Amount:</span>
                    <span className="value">Rs. {(step.amount || 0).toLocaleString('en-IN')}</span>
                  </div>
                  <div className="calc-part">
                    <span className="label">Rate:</span>
                    <span className="value">{step.rate}</span>
                  </div>
                  <div className="calc-result">
                    <span className="label">Tax:</span>
                    <span className="value">= Rs. {(step.tax || 0).toLocaleString('en-IN')}</span>
                  </div>
                </div>
              </div>
            ))}
          </div>
        </div>
      )}

      {result.applicable_rules && result.applicable_rules.length > 0 && (
        <div className="rules-section">
          <details>
            <summary>📋 Rules Applied ({result.applicable_rules.length})</summary>
            <div className="rules-list">
              {result.applicable_rules.map((rule, idx) => (
                <div key={idx} className="rule">
                  <span className="rule-icon">✓</span>
                  <span className="rule-text">{rule}</span>
                </div>
              ))}
            </div>
          </details>
        </div>
      )}
    </div>
  );
}

export default TaxResult;
