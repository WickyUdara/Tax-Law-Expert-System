# ui.py
# Streamlit Frontend for Sri Lankan Income Tax Expert System
# Enhanced version with continued conversation after tax calculation

import streamlit as st
import requests
import json
from typing import List, Dict
import time

# ========================
# PAGE CONFIGURATION
# ========================

st.set_page_config(
    page_title="Sri Lankan Tax Expert System",
    page_icon="💰",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ========================
# CONFIGURATION
# ========================

API_BASE_URL = "http://127.0.0.1:8000/api"
WELCOME_MESSAGE = "Welcome to the Sri Lankan Income Tax Expert System! 👋\n\nI'm your intelligent tax assistant. I'll help you calculate your income tax accurately based on current Sri Lankan tax rules. Let's get started!"

# ========================
# CUSTOM STYLING
# ========================

st.markdown("""
<style>
    .main {
        max-width: 1000px;
        margin: 0 auto;
    }
    .stChatMessage {
        border-radius: 10px;
        padding: 15px;
    }
    .user-message {
        background-color: #E3F2FD;
        text-align: right;
    }
    .assistant-message {
        background-color: #F3E5F5;
    }
    .tax-result {
        background-color: #E8F5E9;
        border-left: 5px solid #4CAF50;
        padding: 15px;
        border-radius: 5px;
        margin: 10px 0;
    }
    .error-message {
        background-color: #FFEBEE;
        border-left: 5px solid #F44336;
        padding: 15px;
        border-radius: 5px;
        margin: 10px 0;
    }
    .info-card {
        background-color: #FFF3E0;
        border-left: 5px solid #FF9800;
        padding: 15px;
        border-radius: 5px;
        margin: 10px 0;
    }
</style>
""", unsafe_allow_html=True)

# ========================
# SESSION STATE MANAGEMENT
# ========================

def initialize_session():
    """Initialize session state variables"""
    if "conversation" not in st.session_state:
        st.session_state.conversation = []
    if "current_step" not in st.session_state:
        st.session_state.current_step = 0
    if "collected_data" not in st.session_state:
        st.session_state.collected_data = {}
    if "tax_result" not in st.session_state:
        st.session_state.tax_result = None
    if "show_explanation" not in st.session_state:
        st.session_state.show_explanation = False
    if "api_available" not in st.session_state:
        st.session_state.api_available = check_api_health()
    if "calculation_done" not in st.session_state:
        st.session_state.calculation_done = False

def check_api_health() -> bool:
    """Check if API is available"""
    try:
        response = requests.get(f"{API_BASE_URL.rsplit('/', 1)[0]}/health", timeout=2)
        return response.status_code == 200
    except:
        return False

# ========================
# API COMMUNICATION FUNCTIONS
# ========================

def get_next_question(step: int, collected_data: Dict) -> Dict:
    """Fetch next question from API"""
    try:
        response = requests.post(
            f"{API_BASE_URL}/get-question",
            json={"step": step, "collected_data": collected_data},
            timeout=30
        )
        if response.status_code == 200:
            return response.json().get("question", {})
        return {"type": "error", "question": "Error fetching question"}
    except requests.exceptions.ConnectionError:
        return {"type": "error", "question": "❌ Cannot connect to API. Is FastAPI running on http://127.0.0.1:8000?"}
    except Exception as e:
        return {"type": "error", "question": f"Error: {str(e)}"}

def calculate_tax(annual_income: float) -> Dict:
    """Send tax calculation request to API"""
    try:
        response = requests.post(
            f"{API_BASE_URL}/calculate-tax",
            json={"annual_income": annual_income},
            timeout=30
        )
        if response.status_code == 200:
            return response.json()
        return {"status": "error", "detail": response.text}
    except requests.exceptions.ConnectionError:
        return {"status": "error", "detail": "Cannot connect to API"}
    except Exception as e:
        return {"status": "error", "detail": str(e)}

def get_explanation(tax_calculation: Dict, question: str = "") -> str:
    """Request explanation from API"""
    try:
        response = requests.post(
            f"{API_BASE_URL}/explain",
            json={"tax_calculation": tax_calculation, "question": question},
            timeout=30
        )
        if response.status_code == 200:
            return response.json().get("explanation", "Unable to generate explanation")
        return "Error generating explanation"
    except Exception as e:
        return f"Error: {str(e)}"

def chat_with_ai(user_message: str, history: List) -> str:
    """Send chat message to AI"""
    try:
        response = requests.post(
            f"{API_BASE_URL}/chat",
            json={"user_message": user_message, "conversation_history": history},
            timeout=30
        )
        if response.status_code == 200:
            return response.json().get("response", "Sorry, I couldn't generate a response")
        return "Error communicating with AI"
    except Exception as e:
        return f"Error: {str(e)}"

# ========================
# UI HELPER FUNCTIONS
# ========================

def display_tax_result(tax_data: Dict):
    """Display formatted tax calculation result"""
    if "data" not in tax_data:
        st.error("Invalid tax data received")
        return
    
    data = tax_data["data"]
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.metric("Gross Income", f"Rs. {data['gross_income']:,.0f}")
    
    with col2:
        st.metric("Taxable Income", f"Rs. {data['taxable_income']:,.0f}")
    
    with col3:
        st.metric("Tax Payable", f"Rs. {data['tax_payable']:,.0f}", 
                 delta=f"{data['effective_tax_rate']:.2f}% Effective Rate")
    
    # Display calculation breakdown
    st.markdown("### 📊 Tax Calculation Breakdown")
    
    for step in data['calculation_steps']:
        if step['slab'] != 'No tax applicable':
            st.info(
                f"**{step['slab']}**\n\n"
                f"Amount: Rs. {step.get('amount', 0):,.0f} × {step['rate']} = Rs. {step.get('tax', 0):,.0f}"
            )
    
    # Display applicable rules
    with st.expander("📋 Rules Applied"):
        for rule in data['applicable_rules']:
            st.text(rule)
    
    return data

def format_currency(amount: float) -> str:
    """Format amount as currency"""
    return f"Rs. {amount:,.2f}"

# ========================
# MAIN STREAMLIT APP
# ========================

def main():
    """Main application function"""
    
    # Initialize session state
    initialize_session()
    
    # Header
    st.markdown("# 💰 Sri Lankan Income Tax Expert System")
    st.markdown("An intelligent rule-based expert system for accurate income tax calculation")
    
    # Check API connection
    if not st.session_state.api_available:
        st.warning(
            "⚠️ **API Connection Issue**\n\n"
            "The FastAPI backend is not running. Please ensure:\n"
            "1. You've installed dependencies: `pip install -r requirements.txt`\n"
            "2. FastAPI is running: `uvicorn main:app --reload`\n"
            "3. It's accessible at: http://127.0.0.1:8000"
        )
        return
    
    # Sidebar - Tax Information & Settings
    with st.sidebar:
        st.markdown("### 📚 Tax Information")
        
        with st.expander("Current Tax Rules (YA 2024/2025)"):
            st.markdown("""
            **Tax-Free Relief:** Rs. 1,200,000 annually
            
            **Progressive Tax Slabs:**
            - First Rs. 500,000: **6%**
            - Next Rs. 500,000: **12%**
            - Next Rs. 500,000: **18%**
            - Next Rs. 500,000: **24%**
            - Next Rs. 500,000: **30%**
            - Balance: **36%**
            
            Tax is calculated on **taxable income** after applying tax-free relief.
            """)
        
        st.markdown("---")
        
        # Reset Button
        if st.button("🔄 Start New Calculation"):
            st.session_state.conversation = []
            st.session_state.current_step = 0
            st.session_state.collected_data = {}
            st.session_state.tax_result = None
            st.session_state.show_explanation = False
            st.session_state.calculation_done = False
            st.rerun()
        
        st.markdown("---")
        
        with st.expander("ℹ️ About This System"):
            st.markdown("""
            This expert system demonstrates:
            
            **Features:**
            - 🤖 Rule-based reasoning
            - 💬 Conversational chatbot interface
            - 🧮 Accurate tax calculation
            - 📖 Detailed explanations
            - 🎯 Step-by-step guidance
            - ❓ Follow-up question support
            
            **Tech Stack:**
            - **Backend:** FastAPI
            - **Rules Engine:** Pure Python
            - **AI:** Google Gemini LLM
            - **Frontend:** Streamlit
            
            **Disclaimer:** This system provides general tax information based on YA 2024/2025 rules. For official tax advice, consult a qualified tax professional.
            """)
    
    # Main Chat Interface
    st.markdown("---")
    st.markdown("### 💬 Tax Consultant Chat")
    
    # Display conversation history
    chat_container = st.container()
    
    with chat_container:
        # Display all messages
        for msg in st.session_state.conversation:
            if msg["role"] == "user":
                st.chat_message("user").write(msg["content"])
            else:
                st.chat_message("assistant").write(msg["content"])
        
        # Display tax result if available
        if st.session_state.tax_result and st.session_state.calculation_done:
            st.markdown("---")
            st.markdown("### ✅ Tax Calculation Result")
            display_tax_result(st.session_state.tax_result)
            
            # Explanation section
            col1, col2 = st.columns(2)
            
            with col1:
                if st.button("📖 Get Detailed Explanation"):
                    st.session_state.show_explanation = True
            
            with col2:
                if st.button("❓ Ask More Questions"):
                    st.session_state.show_explanation = False
            
            if st.session_state.show_explanation:
                st.markdown("---")
                st.markdown("### 📖 Detailed Explanation")
                explanation = get_explanation(
                    st.session_state.tax_result["data"],
                    "Please explain how my tax was calculated"
                )
                st.info(explanation)
    
    # Input Section
    st.markdown("---")
    
    if not st.session_state.calculation_done:
        # Chat input for tax questions
        if st.session_state.current_step == 0:
            # Initial step - show welcome and prompt for income
            col1, col2 = st.columns([3, 1])
            
            with col1:
                income_input = st.number_input(
                    "Enter your annual income (in LKR):",
                    min_value=0.0,
                    step=1000.0,
                    help="Your gross annual income in Sri Lankan Rupees"
                )
            
            with col2:
                if st.button("Calculate Tax", type="primary", use_container_width=True):
                    if income_input >= 0:
                        # Add user input to conversation
                        st.session_state.conversation.append({
                            "role": "user",
                            "content": f"My annual income is Rs. {income_input:,.0f}"
                        })
                        
                        # Calculate tax
                        result = calculate_tax(income_input)
                        
                        if result.get("status") == "success":
                            st.session_state.tax_result = result
                            st.session_state.calculation_done = True
                            
                            # Add assistant response
                            response_msg = f"""Great! I've calculated your tax based on the Year of Assessment 2024/2025 rules.

**Summary:**
- Gross Income: Rs. {result['data']['gross_income']:,.0f}
- Tax Payable: Rs. {result['data']['tax_payable']:,.0f}
- Effective Tax Rate: {result['data']['effective_tax_rate']:.2f}%

You can see the detailed breakdown below. Feel free to ask me any questions about the calculation!"""
                            
                            st.session_state.conversation.append({
                                "role": "assistant",
                                "content": response_msg
                            })
                        else:
                            error_msg = f"❌ Error: {result.get('detail', 'Calculation failed')}"
                            st.session_state.conversation.append({
                                "role": "assistant",
                                "content": error_msg
                            })
                            st.error(error_msg)
                        
                        st.rerun()
    
    # Chat input for follow-up questions (available after calculation)
    if st.session_state.calculation_done:
        user_input = st.chat_input("Ask me about your tax calculation or any tax-related question...")
        
        if user_input:
            # Add user message to conversation
            st.session_state.conversation.append({
                "role": "user",
                "content": user_input
            })
            
            # Get AI response
            ai_response = chat_with_ai(user_input, st.session_state.conversation)
            
            st.session_state.conversation.append({
                "role": "assistant",
                "content": ai_response
            })
            
            st.rerun()
    else:
        # Chat input for initial questions (before calculation)
        if st.session_state.current_step > 0:
            user_input = st.chat_input("Ask me a question about tax calculation...")
            
            if user_input:
                st.session_state.conversation.append({
                    "role": "user",
                    "content": user_input
                })
                
                ai_response = chat_with_ai(user_input, st.session_state.conversation)
                
                st.session_state.conversation.append({
                    "role": "assistant",
                    "content": ai_response
                })
                
                st.rerun()

if __name__ == "__main__":
    main()
