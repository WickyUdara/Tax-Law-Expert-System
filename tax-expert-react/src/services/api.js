// src/services/api.js
import axios from 'axios';

const API_BASE_URL = 'http://127.0.0.1:8000/api';

const api = axios.create({
  baseURL: API_BASE_URL,
  timeout: 30000,
});

export const checkAPIHealth = async () => {
  try {
    const response = await axios.get('http://127.0.0.1:8000/health', { timeout: 5000 });
    return response.status === 200;
  } catch {
    return false;
  }
};

export const calculateTax = async (income) => {
  try {
    const response = await api.post('/calculate-tax', {
      annual_income: income,
    });
    return response.data;
  } catch (error) {
    throw error.response?.data || error.message;
  }
};

export const getExplanation = async (taxCalculation, question = '') => {
  try {
    const response = await api.post('/explain', {
      tax_calculation: taxCalculation,
      question: question,
    });
    return response.data;
  } catch (error) {
    throw error.response?.data || error.message;
  }
};

export const chat = async (message, history = []) => {
  try {
    const response = await api.post('/chat', {
      user_message: message,
      conversation_history: history,
    });
    return response.data;
  } catch (error) {
    throw error.response?.data || error.message;
  }
};

export const getTaxRules = async () => {
  try {
    const response = await api.get('/tax-rules');
    return response.data;
  } catch (error) {
    throw error.response?.data || error.message;
  }
};

export const getFAQs = async () => {
  try {
    const response = await api.get('/faqs');
    return response.data;
  } catch (error) {
    throw error.response?.data || error.message;
  }
};

export const getDeductions = async () => {
  try {
    const response = await api.get('/deductions');
    return response.data;
  } catch (error) {
    throw error.response?.data || error.message;
  }
};

export const getReliefs = async () => {
  try {
    const response = await api.get('/reliefs');
    return response.data;
  } catch (error) {
    throw error.response?.data || error.message;
  }
};

export const getCompliance = async () => {
  try {
    const response = await api.get('/compliance');
    return response.data;
  } catch (error) {
    throw error.response?.data || error.message;
  }
};

export default api;
