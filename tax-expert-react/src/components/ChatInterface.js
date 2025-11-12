// src/components/ChatInterface.js
import React, { useState, useRef, useEffect } from 'react';
import { FiSend } from 'react-icons/fi';
import './ChatInterface.css';
import { chat } from '../services/api';

function ChatInterface() {
  const [messages, setMessages] = useState([
    {
      id: 1,
      role: 'assistant',
      content: 'Hello! 👋 I\'m your Sri Lankan tax consultant. I can help you with:\n\n✓ Tax calculation and planning\n✓ Deductions and reliefs\n✓ Filing requirements\n✓ Professional expenses\n✓ Investment income\n✓ Compliance and penalties\n\nWhat would you like to know about Sri Lankan income tax?'
    }
  ]);
  const [input, setInput] = useState('');
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');
  const messagesEndRef = useRef(null);

  const scrollToBottom = () => {
    messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' });
  };

  useEffect(() => {
    scrollToBottom();
  }, [messages]);

  const handleSendMessage = async () => {
    if (!input.trim()) return;

    setError('');
    
    const userMessage = {
      id: messages.length + 1,
      role: 'user',
      content: input
    };
    
    setMessages(prev => [...prev, userMessage]);
    setInput('');
    setLoading(true);

    try {
      const data = await chat(input, messages);
      
      if (data.status === 'success') {
        const assistantMessage = {
          id: messages.length + 2,
          role: 'assistant',
          content: data.response
        };
        setMessages(prev => [...prev, assistantMessage]);
      } else {
        setError('Error getting response');
      }
    } catch (err) {
      setError(err.detail || 'Error communicating with AI');
      setMessages(prev => prev.slice(0, -1));
    } finally {
      setLoading(false);
    }
  };

  const handleKeyPress = (e) => {
    if (e.key === 'Enter' && !e.shiftKey) {
      e.preventDefault();
      handleSendMessage();
    }
  };

  const quickQuestions = [
    'What are the current tax rates?',
    'What deductions can I claim?',
    'When is the filing deadline?',
    'Tell me about tax reliefs',
  ];

  return (
    <div className="chat-wrapper">
      <div className="chat-card">
        <div className="chat-header">
          <h2>💬 Tax Consultant Chat</h2>
          <p>Ask me anything about Sri Lankan income tax</p>
        </div>

        <div className="messages-area">
          {messages.map(msg => (
            <div key={msg.id} className={`message-group ${msg.role}`}>
              <div className={`message-bubble ${msg.role}`}>
                {msg.content}
              </div>
            </div>
          ))}
          
          {loading && (
            <div className="message-group assistant">
              <div className="message-bubble assistant typing">
                <span></span>
                <span></span>
                <span></span>
              </div>
            </div>
          )}
          
          <div ref={messagesEndRef} />
        </div>

        {error && (
          <div className="error-alert">
            ⚠️ {error}
          </div>
        )}

        {messages.length <= 1 && (
          <div className="quick-questions-area">
            <p className="quick-label">Quick Questions:</p>
            <div className="quick-buttons">
              {quickQuestions.map((q, idx) => (
                <button
                  key={idx}
                  className="quick-button"
                  onClick={() => setInput(q)}
                >
                  {q}
                </button>
              ))}
            </div>
          </div>
        )}

        <div className="input-area">
          <div className="input-container">
            <textarea
              value={input}
              onChange={(e) => setInput(e.target.value)}
              onKeyPress={handleKeyPress}
              placeholder="Type your tax question here..."
              disabled={loading}
              rows="2"
            />
            <button
              className="send-button"
              onClick={handleSendMessage}
              disabled={loading || !input.trim()}
              title="Send message (or press Enter)"
            >
              <FiSend />
            </button>
          </div>
          <small className="input-hint">Press Shift+Enter for new line</small>
        </div>
      </div>
    </div>
  );
}

export default ChatInterface;
