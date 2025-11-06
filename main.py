from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import google.generativeai as genai
from tax_rules_simple import calculate_tax
from tax_knowledge_base import knowledge_base
import os
from dotenv import load_dotenv
import json

# Load environment variables
load_dotenv()

# Configure Gemini API
GEMINI_API_KEY = os.getenv('GEMINI_API_KEY', '')
if GEMINI_API_KEY:
    try:
        genai.configure(api_key=GEMINI_API_KEY)
    except:
        GEMINI_API_KEY = ''

# Initialize FastAPI app
app = FastAPI(title="Sri Lankan Tax Expert System", version="2.0.0")

# Add CORS middleware for Streamlit integration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ========================
# DATA MODELS
# ========================

class TaxInputRequest(BaseModel):
    """Request model for tax calculation"""
    annual_income: float
    description: str = ""

class ChatMessage(BaseModel):
    """Request model for chat messages"""
    user_message: str
    conversation_history: list = []

class ExplanationRequest(BaseModel):
    """Request model for explanation"""
    tax_calculation: dict
    question: str = ""

class QuestionRequest(BaseModel):
    """Request model to get next question"""
    step: int = 0
    collected_data: dict = {}

# ========================
# HELPER FUNCTIONS
# ========================

def use_gemini_for_response(prompt: str) -> str:
    """
    Use Gemini LLM to make the response more conversational and user-friendly
    """
    if not GEMINI_API_KEY:
        return "Gemini API not configured. System working in text mode."
    
    try:
        model = genai.GenerativeModel('gemini-2.5-flash')
        response = model.generate_content(prompt)
        return response.text
    except Exception as e:
        return f"Error: {str(e)}"

def get_next_question(step: int, collected_data: dict) -> dict:
    """Get the next question in the chatbot flow"""
    questions = {
        0: {
            "type": "welcome",
            "question": "Welcome to the Sri Lankan Income Tax Expert System! 👋\n\nI'm your intelligent tax assistant with comprehensive knowledge of Sri Lankan tax rules. I can help you with:\n✓ Calculate your income tax\n✓ Explain tax deductions and reliefs\n✓ Answer questions about tax compliance\n✓ Provide guidance on professional expenses\n✓ Advise on special tax cases\n\nLet's get started!",
            "follow_up": "What is your annual income in Sri Lankan Rupees (LKR)?"
        },
        1: {
            "type": "income_input",
            "question": "Please enter your annual income (in LKR). For example, if you earn Rs. 2,500,000 per year, enter: 2500000",
            "field": "annual_income"
        }
    }
    
    if step in questions:
        question_data = questions[step].copy()
        
        # Substitute collected data into question template
        if "{annual_income" in question_data.get("question", ""):
            question_data["question"] = question_data["question"].format(
                annual_income=collected_data.get('annual_income', 0)
            )
        
        return question_data
    
    return {"type": "complete", "question": "How can I help you further?"}

# ========================
# API ENDPOINTS
# ========================

@app.get("/")
def read_root():
    """Root endpoint"""
    return {
        "message": "Sri Lankan Income Tax Expert System",
        "version": "2.0.0",
        "knowledge_base": "Comprehensive tax knowledge integrated",
        "endpoints": {
            "calculate_tax": "/api/calculate-tax",
            "get_question": "/api/get-question",
            "explain_calculation": "/api/explain",
            "chat": "/api/chat",
            "tax_rules": "/api/tax-rules",
            "tax_faqs": "/api/faqs",
            "knowledge_summary": "/api/knowledge-summary"
        }
    }

@app.post("/api/calculate-tax")
def calculate_income_tax(request: TaxInputRequest):
    """
    Calculate income tax for given annual income
    Using Rule-Based Expert System
    """
    try:
        if request.annual_income < 0:
            raise HTTPException(status_code=400, detail="Income cannot be negative")
        
        # Run tax calculation through expert system
        result = calculate_tax(request.annual_income)
        
        if not result['success']:
            raise HTTPException(status_code=400, detail=result.get('error', 'Calculation failed'))
        
        return {
            "status": "success",
            "data": {
                "gross_income": result['gross_income'],
                "tax_free_relief": result['tax_free_relief'],
                "taxable_income": result['taxable_income'],
                "tax_payable": result['tax_payable'],
                "effective_tax_rate": result['effective_tax_rate'],
                "calculation_steps": result['calculation_steps'],
                "applicable_rules": result['applicable_rules']
            }
        }
    except HTTPException as e:
        raise e
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/api/get-question")
def get_question(request: QuestionRequest):
    """Get next question in the chatbot flow"""
    try:
        question = get_next_question(request.step, request.collected_data)
        return {
            "status": "success",
            "question": question
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/api/explain")
def explain_calculation(request: ExplanationRequest):
    """Provide detailed explanation for tax calculation with knowledge base"""
    try:
        tax_calc = request.tax_calculation
        
        explanation_prompt = f"""
        You are an expert Sri Lankan tax advisor. A taxpayer has the following income tax calculation:
        
        Gross Income: Rs. {tax_calc.get('gross_income', 0):,}
        Taxable Income: Rs. {tax_calc.get('taxable_income', 0):,}
        Tax Payable: Rs. {tax_calc.get('tax_payable', 0):,}
        Effective Tax Rate: {tax_calc.get('effective_tax_rate', 0):.2f}%
        
        Calculation Steps:
        {json.dumps(tax_calc.get('calculation_steps', []), indent=2)}
        
        Rules Applied:
        {json.dumps(tax_calc.get('applicable_rules', []), indent=2)}
        
        User's Question: {request.question if request.question else "Explain how this tax was calculated"}
        
        Based on your expertise in Sri Lankan income tax (YA 2024/2025), provide a clear explanation covering:
        1. How the tax-free relief was applied
        2. How the progressive tax slabs work
        3. Why they owe this amount of tax
        4. Any potential deductions or reliefs they might qualify for
        
        Be conversational, helpful, and provide practical advice. Include information about:
        - Professional expense deductions
        - Available tax reliefs
        - Filing and compliance requirements
        - Penalties if applicable
        """
        
        if GEMINI_API_KEY:
            explanation = use_gemini_for_response(explanation_prompt)
        else:
            # Fallback explanation
            explanation = f"""
            Based on the Sri Lankan tax rules for Year of Assessment 2024/2025:
            
            1. Your gross annual income is Rs. {tax_calc.get('gross_income', 0):,}
            2. A tax-free relief of Rs. 1,200,000 is first deducted from your income
            3. The remaining amount (Rs. {tax_calc.get('taxable_income', 0):,}) is taxed using progressive slabs
            4. Your total tax payable is Rs. {tax_calc.get('tax_payable', 0):,}
            5. This represents an effective tax rate of {tax_calc.get('effective_tax_rate', 0):.2f}% on your gross income
            
            POTENTIAL DEDUCTIONS YOU MIGHT QUALIFY FOR:
            - Professional expenses (if self-employed)
            - Medical expenses
            - Housing loan interest
            - Insurance premiums
            - Education expenses
            - Pension contributions
            
            Make sure to keep all receipts and documentation for claims!
            """
        
        return {
            "status": "success",
            "explanation": explanation
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/api/chat")
def chat_endpoint(request: ChatMessage):
    """Chatbot endpoint with comprehensive tax knowledge"""
    try:
        # Check if user is asking about specific tax topics
        user_message_lower = request.user_message.lower()
        
        # Get relevant knowledge from knowledge base
        kb_info = knowledge_base.get_tax_info_by_query(request.user_message)
        
        # Build conversation history for context
        conversation_context = "\n".join([
            f"{'User' if msg.get('role') == 'user' else 'Assistant'}: {msg.get('content', '')}"
            for msg in request.conversation_history[-5:]
        ])
        
        # Enhanced prompt with knowledge base information
        prompt = f"""You are an expert Sri Lankan income tax consultant with comprehensive knowledge of the tax system.

        KNOWLEDGE BASE - AVAILABLE INFORMATION:
        {json.dumps(kb_info.get('data', {}), indent=2, default=str)}
        
        TAX RULES CONTEXT (YA 2024/2025):
        - Tax Year: 2024/2025
        - Tax-Free Relief: Rs. 1,200,000 (increasing to Rs. 1,800,000 from April 1, 2025)
        - Progressive Tax Slabs: 6%, 12%, 18%, 24%, 30%, 36%
        - Special rates for certain businesses: 40-45%
        - Foreign income rate: 15%
        - Terminal benefits special rates: 0%, 6%, 12%
        
        DEDUCTIBLE EXPENSES:
        - Professional expenses, office rent, equipment
        - Travel, insurance, professional development
        - Depreciation on capital assets
        - Charitable donations
        - Bad debts
        
        TAX RELIEFS:
        - Medical expenses
        - Housing loan interest
        - Life insurance premiums
        - Education expenses
        - Pension contributions
        - Disabled person relief
        
        COMPLIANCE REQUIREMENTS:
        - File if income > Rs. 300,000
        - Keep records for 5 years minimum
        - Late payment: 1% interest per month
        - Late filing penalties apply
        - Refund limits: Rs. 60,000 annually (Rs. 180,000 from April 1, 2025)
        
        Conversation History:
        {conversation_context}
        
        User's Question: {request.user_message}
        
        Provide a helpful, accurate response based on the knowledge base and your expertise.
        Be conversational and provide practical advice. Include specific examples when relevant.
        """
        
        if GEMINI_API_KEY:
            response = use_gemini_for_response(prompt)
        else:
            # Basic response using knowledge base
            response = f"""I can help you with information about Sri Lankan income tax.
            
Topic: {kb_info.get('category', 'General Tax Information')}

Available information: {json.dumps(list(kb_info.get('data', {}).keys())[:5], indent=2)}

Please ask me specific questions like:
- What are the tax deductions?
- What is the filing deadline?
- What tax reliefs can I claim?
- Tell me about professional expense deductions
- What penalties apply for late filing?
"""
        
        return {
            "status": "success",
            "response": response
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/api/tax-rules")
def get_tax_rules():
    """Get comprehensive tax rules information"""
    rules_info = knowledge_base.tax_rules
    return {
        "status": "success",
        "year": rules_info.get("current_year", "2024/2025"),
        "tax_free_relief": rules_info.get("tax_free_relief"),
        "tax_slabs": rules_info.get("progressive_tax_slabs"),
        "employment_terminal_benefits": rules_info.get("employment_terminal_benefits"),
        "special_business_income": rules_info.get("special_business_income"),
        "foreign_income": rules_info.get("foreign_income")
    }

@app.get("/api/faqs")
def get_faqs():
    """Get frequently asked questions"""
    faqs = knowledge_base.get_faqs()
    return {
        "status": "success",
        "total_faqs": len(faqs),
        "faqs": faqs
    }

@app.get("/api/knowledge-summary")
def get_knowledge_summary():
    """Get summary of available knowledge in the system"""
    summary = knowledge_base.get_information_summary()
    return {
        "status": "success",
        "summary": summary
    }

@app.get("/api/deductions")
def get_deductions():
    """Get information about tax deductions"""
    return {
        "status": "success",
        "deductions": knowledge_base.deductions
    }

@app.get("/api/reliefs")
def get_reliefs():
    """Get information about tax reliefs"""
    return {
        "status": "success",
        "reliefs": knowledge_base.reliefs
    }

@app.get("/api/compliance")
def get_compliance_info():
    """Get compliance and filing information"""
    return {
        "status": "success",
        "compliance": knowledge_base.compliance
    }

@app.get("/api/special-cases")
def get_special_cases():
    """Get information about special tax cases"""
    return {
        "status": "success",
        "special_cases": knowledge_base.special_cases
    }

@app.get("/health")
def health_check():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "service": "Sri Lankan Tax Expert System",
        "version": "2.0.0",
        "knowledge_base": "Enhanced with comprehensive tax information"
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)
