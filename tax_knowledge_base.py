class TaxKnowledgeBase:
    """Comprehensive tax knowledge base with real rules and information"""
    
    def __init__(self):
        self.tax_rules = self._initialize_tax_rules()
        self.deductions = self._initialize_deductions()
        self.reliefs = self._initialize_reliefs()
        self.special_cases = self._initialize_special_cases()
        self.compliance = self._initialize_compliance_info()
    
    def _initialize_tax_rules(self) -> dict:
        """Initialize comprehensive tax rules"""
        return {
            "current_year": "2024/2025",
            "tax_free_relief": {
                "amount": 1_200_000,
                "description": "Annual tax-free relief for individuals",
                "upcoming_change": "From April 1, 2025: Rs. 1,800,000"
            },
            "progressive_tax_slabs": [
                {"range": "First Rs. 500,000", "rate": 0.06, "note": "6%"},
                {"range": "Next Rs. 500,000", "rate": 0.12, "note": "12%"},
                {"range": "Next Rs. 500,000", "rate": 0.18, "note": "18%"},
                {"range": "Next Rs. 500,000", "rate": 0.24, "note": "24%"},
                {"range": "Next Rs. 500,000", "rate": 0.30, "note": "30%"},
                {"range": "Balance", "rate": 0.36, "note": "36%"}
            ],
            "employment_terminal_benefits": {
                "first_10_million": 0.00,
                "next_10_million": 0.06,
                "balance": 0.12,
                "description": "Special tax rates for terminal benefits like gratuity"
            },
            "special_business_income": {
                "betting_gaming_liquor_tobacco": 0.40,
                "description": "Higher rate (40%) for betting, gaming, liquor, and tobacco businesses"
            },
            "foreign_income": {
                "rate": 0.15,
                "description": "Foreign income in foreign currency sent through banks",
                "conditions": "Income from services utilized outside Sri Lanka"
            }
        }
    
    def _initialize_deductions(self) -> dict:
        """Initialize allowed tax deductions"""
        return {
            "professional_expenses": {
                "description": "Expenses incurred in earning income",
                "examples": [
                    "Office rent and utilities",
                    "Professional equipment and tools",
                    "Consulting and professional fees",
                    "Travel expenses for business",
                    "Insurance premiums",
                    "Professional development and training"
                ],
                "requirement": "Must be directly related to earning income"
            },
            "depreciation_capital_allowances": {
                "description": "Depreciation on capital assets",
                "types": [
                    {"asset": "Plant and machinery", "rate": "Varies by type"},
                    {"asset": "Buildings (non-residential)", "rate": "5%"},
                    {"asset": "Office equipment", "rate": "15-20%"},
                    {"asset": "Vehicles", "rate": "20-30%"}
                ],
                "note": "Must follow Inland Revenue Act guidelines"
            },
            "interest_on_loans": {
                "description": "Interest on business loans",
                "conditions": [
                    "Loan must be used for business purposes",
                    "Interest must be for business income earning"
                ]
            },
            "donations_contributions": {
                "description": "Charitable donations to registered organizations",
                "limit": "Maximum deduction allowed per tax rules",
                "requirement": "Receipts from registered charitable institutions required"
            },
            "bad_debts": {
                "description": "Debts written off as irrecoverable",
                "conditions": [
                    "Debt must be related to business income",
                    "Must be proven irrecoverable",
                    "Proper documentation required"
                ]
            }
        }
    
    def _initialize_reliefs(self) -> dict:
        """Initialize tax reliefs and exemptions"""
        return {
            "earned_income_relief": {
                "description": "Relief on earned income from employment or self-employment",
                "conditions": "Income from personal labor or professional services"
            },
            "medical_expenses_relief": {
                "description": "Relief on medical expenses",
                "conditions": "For self and family members",
                "documentation": "Medical bills and receipts required"
            },
            "life_insurance_relief": {
                "description": "Relief on life insurance premiums",
                "limit": "Specified percentage of income",
                "documentation": "Insurance policy and premium receipts"
            },
            "housing_loan_interest": {
                "description": "Relief on housing loan interest",
                "conditions": "Owner-occupied residential property",
                "limit": "Maximum interest amount specified by law"
            },
            "education_relief": {
                "description": "Relief on education expenses",
                "eligible": [
                    "School fees",
                    "University tuition",
                    "Professional course fees",
                    "Skills development training"
                ]
            },
            "pension_contributions": {
                "description": "Relief on approved pension scheme contributions",
                "conditions": "Must be approved by Inland Revenue Department",
                "benefit": "Provides retirement security"
            },
            "disabled_person_relief": {
                "description": "Additional relief for persons with disabilities",
                "conditions": "Registered with appropriate authorities",
                "amount": "As per tax law provisions"
            }
        }
    
    def _initialize_special_cases(self) -> dict:
        """Initialize special tax cases and scenarios"""
        return {
            "self_employed_professionals": {
                "category": [
                    "Doctors",
                    "Lawyers",
                    "Engineers",
                    "Accountants",
                    "Architects",
                    "Consultants"
                ],
                "special_rules": [
                    "Can claim professional expenses",
                    "Depreciation on equipment",
                    "Office space costs",
                    "Professional development"
                ],
                "documentation": "Maintain proper business records and receipts"
            },
            "rental_income": {
                "description": "Income from renting properties",
                "taxable": True,
                "deductible_expenses": [
                    "Maintenance and repairs",
                    "Property taxes",
                    "Insurance premiums",
                    "Management fees",
                    "Depreciation on building"
                ]
            },
            "investment_income": {
                "types": [
                    {"source": "Dividends", "rate": "Varies"},
                    {"source": "Interest", "rate": "Taxable"},
                    {"source": "Capital gains", "rate": "Varies"},
                    {"source": "Rental income", "rate": "Standard"}
                ]
            },
            "capital_gains": {
                "description": "Gains from sale of assets",
                "holding_period": "Important for tax treatment",
                "long_term": "More favorable rates in some cases",
                "exemptions": [
                    "Sale of personal residence (under conditions)",
                    "Sale of small business assets"
                ]
            },
            "non_resident_income": {
                "description": "Income earned by non-residents in Sri Lanka",
                "special_rate": "14% remittance tax on profits",
                "conditions": "Foreign currency remitted through banks"
            }
        }
    
    def _initialize_compliance_info(self) -> dict:
        """Initialize compliance and filing information"""
        return {
            "filing_requirements": {
                "who_must_file": [
                    "Individuals with income above Rs. 300,000",
                    "Self-employed persons",
                    "Business owners",
                    "Professional practitioners",
                    "Anyone with multiple income sources"
                ],
                "annual_tax_return": {
                    "form": "ITN 1 (Individual Tax Return)",
                    "deadline": "Last day of the 4th month after year-end",
                    "penalty_for_late_filing": "Escalating penalties apply"
                }
            },
            "tax_payment_schedule": {
                "advance_tax": {
                    "description": "Tax paid in advance during the year",
                    "installments": "Quarterly or as per income stream",
                    "requirement": "For those earning above certain threshold"
                },
                "final_settlement": {
                    "description": "Final payment when filing annual return",
                    "due_date": "With tax return submission",
                    "refund": "Available if advance tax exceeds liability"
                }
            },
            "refund_process": {
                "current_year": {
                    "annual_limit": "Rs. 60,000",
                    "quarterly_limit": "Rs. 15,000"
                },
                "from_april_1_2025": {
                    "annual_limit": "Rs. 180,000",
                    "quarterly_limit": "Rs. 45,000"
                },
                "claim_period": "Within 30 months from end of assessment year",
                "documentation": "Tax return and supporting documents required"
            },
            "penalties_and_interest": {
                "late_payment_interest": {
                    "rate": "1% per month",
                    "note": "Accrues on unpaid tax amount"
                },
                "late_filing_penalty": {
                    "description": "Escalating penalty for late return filing",
                    "range": "From 10% to substantial amounts"
                },
                "false_declaration_penalty": {
                    "description": "Penalty for providing false information",
                    "severity": "Up to 5 times the tax undercharged"
                },
                "non_compliance_penalty": {
                    "description": "For non-cooperation with tax authorities",
                    "range": "Significant amounts"
                }
            },
            "record_keeping": {
                "requirement": "Maintain records for 5 years minimum",
                "records_to_keep": [
                    "Income documents (salary slips, invoices)",
                    "Expense receipts",
                    "Bank statements",
                    "Investment records",
                    "Loan and interest documentation",
                    "Professional practice records"
                ],
                "digital_records": "Electronic records accepted"
            },
            "audit_assessment": {
                "description": "Tax authorities may conduct audit",
                "trigger": [
                    "High income claims",
                    "Large expense deductions",
                    "Random selection",
                    "Suspicious transactions"
                ],
                "rights": [
                    "Right to representation",
                    "Right to appeal assessment",
                    "Access to assessment reasoning"
                ]
            }
        }
    
    def get_tax_info_by_query(self, query: str) -> dict:
        """Get tax information based on user query"""
        query_lower = query.lower()
        
        # Search in different knowledge areas
        if any(word in query_lower for word in ['relief', 'exempt', 'allowance']):
            return {
                "category": "Tax Reliefs and Exemptions",
                "data": self.reliefs
            }
        elif any(word in query_lower for word in ['deduction', 'expense', 'cost']):
            return {
                "category": "Tax Deductions",
                "data": self.deductions
            }
        elif any(word in query_lower for word in ['filing', 'return', 'deadline', 'penalty']):
            return {
                "category": "Compliance and Filing",
                "data": self.compliance
            }
        elif any(word in query_lower for word in ['business', 'self-employed', 'professional', 'rental', 'investment']):
            return {
                "category": "Special Cases",
                "data": self.special_cases
            }
        elif any(word in query_lower for word in ['rate', 'slab', 'tax', 'rate']):
            return {
                "category": "Tax Rules and Rates",
                "data": self.tax_rules
            }
        
        return {
            "category": "General Tax Information",
            "data": self.tax_rules
        }
    
    def get_faqs(self) -> list:
        """Get frequently asked questions with answers"""
        return [
            {
                "question": "What is the annual tax-free relief in Sri Lanka for 2024/2025?",
                "answer": f"Rs. 1,200,000 (Will increase to Rs. 1,800,000 from April 1, 2025)"
            },
            {
                "question": "What are the tax slabs for 2024/2025?",
                "answer": "6% (First 500K), 12% (Next 500K), 18% (Next 500K), 24% (Next 500K), 30% (Next 500K), 36% (Balance)"
            },
            {
                "question": "What professional expenses can I deduct?",
                "answer": "Office rent, equipment, professional fees, travel, insurance, training - all directly related to earning income"
            },
            {
                "question": "When do I need to file a tax return?",
                "answer": "If income exceeds Rs. 300,000 annually. Deadline: Last day of 4th month after year-end"
            },
            {
                "question": "What documents should I keep?",
                "answer": "Keep all income, expense, and investment documents for minimum 5 years"
            },
            {
                "question": "Can I claim medical expenses as deduction?",
                "answer": "Yes, subject to specified limits and with proper documentation"
            },
            {
                "question": "What is the penalty for late tax payment?",
                "answer": "1% per month interest on unpaid tax amount"
            },
            {
                "question": "What happens if I submit false information?",
                "answer": "Penalty up to 5 times the tax undercharged"
            },
            {
                "question": "Can I claim housing loan interest relief?",
                "answer": "Yes, for owner-occupied residential property, subject to maximum limits"
            },
            {
                "question": "What is the refund limit if I overpaid tax?",
                "answer": "Currently Rs. 60,000 annually (Rs. 180,000 from April 1, 2025)"
            }
        ]
    
    def get_information_summary(self) -> str:
        """Get a summary of available tax information"""
        return """
        Sri Lankan Income Tax Knowledge Base - 2024/2025
        ================================================
        
        AVAILABLE INFORMATION:
        
        1. TAX RATES & SLABS
           - Progressive tax rates from 6% to 36%
           - Special rates for different income types
           - Terminal benefits and foreign income rates
        
        2. TAX RELIEFS & EXEMPTIONS
           - Tax-free relief: Rs. 1,200,000
           - Medical expenses relief
           - Housing loan interest relief
           - Life insurance premiums
           - Education expenses
           - Pension contributions
        
        3. DEDUCTIBLE EXPENSES
           - Professional expenses
           - Depreciation on capital assets
           - Business loan interest
           - Charitable donations
           - Bad debts
        
        4. SPECIAL TAX CASES
           - Self-employed professionals
           - Rental income
           - Investment income
           - Capital gains
           - Non-resident income
        
        5. COMPLIANCE & FILING
           - Filing requirements
           - Tax payment schedule
           - Refund process
           - Penalties and interest
           - Record keeping requirements
           - Audit and assessment procedures
        
        Ask me anything about Sri Lankan income tax!
        """

# Create global instance
knowledge_base = TaxKnowledgeBase()