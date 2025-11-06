# Sri Lankan Income Tax Expert System

A **rule-based expert system** built with Experta, FastAPI, and Streamlit that provides intelligent income tax consulting for Sri Lanka. The system demonstrates all key features of an expert system including inference engine, knowledge base, rule application, and user-friendly explanation capabilities.

## 🎯 Features

### Expert System Capabilities
- ✅ **Rule-Based Reasoning**: Uses Experta library to implement tax rules and reasoning
- ✅ **Knowledge Base**: Complete tax rules for Sri Lankan Year of Assessment 2024/2025
- ✅ **Inference Engine**: Applies rules progressively to calculate tax
- ✅ **Explanation Module**: Provides detailed explanations of calculations and rules applied
- ✅ **Conversational Interface**: Chatbot-style interaction asking questions one by one
- ✅ **LLM Integration**: Google Gemini for friendly, natural language responses

### Technical Features
- 🔧 **FastAPI Backend**: RESTful API endpoints for tax calculation and explanations
- 💬 **Streamlit UI**: Interactive web interface for user consultation
- 📚 **Modular Architecture**: Separable rules engine, backend, and frontend
- 🔌 **API-Driven**: Easy to integrate with other systems
- 🎨 **Professional UI**: Clean, intuitive interface with real-time feedback

## 📋 Project Structure

```
sri-lankan-tax-expert/
├── tax_rules.py          # Experta rule engine for tax calculations
├── main.py               # FastAPI backend with API endpoints
├── ui.py                 # Streamlit frontend
├── requirements.txt      # Python dependencies
├── .env.example          # Environment variables template
├── README.md             # This file
└── localhost_setup.sh    # Setup script (Linux/Mac)
```

## 🚀 Quick Start

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)
- Git

### Step 1: Clone/Download Project

```bash
# If you have the code as a zip file, extract it to a folder
cd sri-lankan-tax-expert
```

### Step 2: Create Virtual Environment

**On Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**On macOS/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Setup Environment Variables

```bash
# Copy the example environment file
cp .env.example .env

# Edit .env file and add your Gemini API key
# GEMINI_API_KEY=your_key_here
```

**Getting Gemini API Key:**
1. Go to [Google AI Studio](https://makersuite.google.com/app/apikey)
2. Click "Create API Key"
3. Copy the key and paste it in `.env` file

*Note: Gemini API is optional. The system works without it, but explanations will be less personalized.*

### Step 5: Run the Application

**Terminal 1 - Start FastAPI Backend:**
```bash
uvicorn main:app --reload
```

You should see:
```
INFO:     Uvicorn running on http://127.0.0.1:8000
```

**Terminal 2 - Start Streamlit Frontend:**
```bash
streamlit run ui.py
```

You should see:
```
You can now view your Streamlit app in your browser.
Local URL: http://localhost:8501
```

### Step 6: Open in Browser

Open your web browser and go to: **http://localhost:8501**

## 📖 How to Use

### 1. **Enter Your Income**
   - Enter your annual income in Sri Lankan Rupees (LKR)
   - Click "Calculate Tax"

### 2. **View Tax Calculation**
   - See your gross income, taxable income, and tax payable
   - Review the breakdown by tax slabs
   - Check which rules were applied

### 3. **Get Explanations**
   - Click "Get Detailed Explanation" to understand how tax was calculated
   - Ask follow-up questions about the calculation
   - System uses AI to provide conversational responses

### 4. **Ask Tax Questions**
   - Use the chat interface to ask tax-related questions
   - Get instant answers about tax rules and calculations
   - Start new calculations from the sidebar

## 🧠 Expert System Architecture

### Knowledge Base (tax_rules.py)
```
Fact: UserInfo (annual_income)
Rule 1: Income Validation
Rule 2: Tax-Free Relief (Rs. 1,200,000)
Rule 3: Progressive Tax Calculation
Rule 4: Tax Summary Generation
```

### Inference Engine
The system uses **forward chaining** to:
1. Validate user income
2. Apply tax-free relief
3. Calculate progressive tax based on slabs
4. Generate detailed explanations

### Rules Applied (2024/2025)
- **Tax-Free Relief**: Rs. 1,200,000 annually
- **Tax Slabs** (on taxable income):
  - First Rs. 500,000: 6%
  - Next Rs. 500,000: 12%
  - Next Rs. 500,000: 18%
  - Next Rs. 500,000: 24%
  - Next Rs. 500,000: 30%
  - Balance: 36%

## 📊 Example Calculation

**Input:** Annual Income = Rs. 3,000,000

**Process:**
1. Gross Income: Rs. 3,000,000
2. Less: Tax-Free Relief: Rs. 1,200,000
3. Taxable Income: Rs. 1,800,000

**Tax Calculation:**
- First Rs. 500,000 @ 6% = Rs. 30,000
- Next Rs. 500,000 @ 12% = Rs. 60,000
- Next Rs. 300,000 @ 18% = Rs. 54,000
- **Total Tax: Rs. 144,000**
- **Effective Rate: 4.8%**

## 🔌 API Endpoints

### Calculate Tax
```bash
POST /api/calculate-tax
{
    "annual_income": 3000000
}
```

### Get Explanation
```bash
POST /api/explain
{
    "tax_calculation": {...},
    "question": "How was my tax calculated?"
}
```

### Chat with AI
```bash
POST /api/chat
{
    "user_message": "What is the tax-free relief?",
    "conversation_history": [...]
}
```

### Get Tax Rules
```bash
GET /api/tax-rules
```

## 🛠️ Troubleshooting

### Issue: "Cannot connect to API"
**Solution:**
- Make sure FastAPI is running: `uvicorn main:app --reload`
- Check that it's on http://127.0.0.1:8000
- Ensure both terminals are in the project directory

### Issue: "ModuleNotFoundError: No module named 'experta'"
**Solution:**
```bash
pip install experta
```

### Issue: Gemini API errors
**Solution:**
- Check your API key is correct in `.env` file
- Verify the key is active at [Google AI Studio](https://makersuite.google.com/app/apikey)
- System works without API key (with basic explanations)

### Issue: Port 8000 or 8501 already in use
**Solution:**
```bash
# For FastAPI (change port)
uvicorn main:app --reload --port 8001

# For Streamlit (change port in .env)
# Then update ui.py API_BASE_URL
```

## 📝 Project Customization

### Add More Tax Rules
Edit `tax_rules.py`:
```python
@Rule(TaxFacts(status='relief_applied'))
def new_rule(self):
    # Your rule logic here
    pass
```

### Modify Questions
Edit `main.py` in `get_next_question()` function:
```python
questions = {
    0: {"question": "Your question here"},
    ...
}
```

### Style Changes
Edit the CSS in `ui.py` under "CUSTOM STYLING" section.

## 📚 Learning Resources

### Expert Systems Concepts
- [Experta Documentation](https://github.com/nilp0inter/experta)
- [Rule-Based Systems](https://www.geeksforgeeks.org/expert-system-in-ai/)
- [Inference Engines](https://en.wikipedia.org/wiki/Inference_engine)

### Framework Documentation
- [FastAPI](https://fastapi.tiangolo.com/)
- [Streamlit](https://docs.streamlit.io/)
- [Google Generative AI](https://ai.google.dev/tutorials/python_quickstart)

### Sri Lankan Tax Rules
- [Inland Revenue Department](https://www.taxadvisor.lk/)
- [Year of Assessment 2024/2025](https://cma-srilanka.org/)

## 🎓 Educational Value

This project demonstrates:
1. **Expert System Development**: Rule-based reasoning and inference
2. **Backend Development**: REST API design with FastAPI
3. **Frontend Development**: Interactive UI with Streamlit
4. **AI Integration**: LLM usage for natural language responses
5. **Software Architecture**: Modular, scalable design
6. **Tax Knowledge**: Real-world domain knowledge application

## 💡 Features Showcased

### Expert System Features
- ✅ Facts and Rules
- ✅ Knowledge Base
- ✅ Inference Engine
- ✅ Explanation Module
- ✅ Forward Chaining
- ✅ Rule Application Tracking

### Professional Development
- ✅ API-Driven Architecture
- ✅ Error Handling
- ✅ Environment Configuration
- ✅ Code Documentation
- ✅ Modular Design
- ✅ Production-Ready Code

## 📄 License

This project is created for educational purposes.

## 🤝 Contributing

Feel free to fork, modify, and extend this project for your learning!

## 📧 Support

For issues or questions:
1. Check the Troubleshooting section
2. Review the code comments
3. Check API logs in the terminal

## 🎉 Success Indicators

You'll know everything is working when:
- ✅ Streamlit opens without errors on http://localhost:8501
- ✅ FastAPI is running on http://127.0.0.1:8000
- ✅ You can enter an income and get a tax calculation
- ✅ Tax breakdown shows correct slabs and amounts
- ✅ Explanation button provides detailed responses
- ✅ Chat works for follow-up questions

---

**Happy Tax Consulting! 💰**

Built with ❤️ using Experta, FastAPI, and Streamlit
