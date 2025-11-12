from experta import *
import json
from datetime import datetime

class TaxFacts(Fact):
    """Facts about a taxpayer"""
    pass

class TaxCalculation(Fact):
    """Tax calculation results"""
    pass

class UserInfo(Fact):
    """User information facts"""
    pass

class TaxExplanation(Fact):
    """Stores explanation for user"""
    pass

class TaxRulesEngine(KnowledgeEngine):
    """Main tax calculation engine using rule-based reasoning"""
    
    def __init__(self):
        super().__init__()
        self.tax_calculation_steps = []
        self.applicable_rules = []
        self.final_tax = 0
        self.taxable_income = 0
        self.explanations = {}
    
    # =======================
    # STEP 1: INCOME VALIDATION RULES
    # =======================
    
    @Rule(UserInfo(annual_income=MATCH.income) & (lambda income: income < 0))
    def invalid_negative_income(self):
        """Reject negative income"""
        self.declare(TaxFacts(status='error', message='Income cannot be negative'))
        self.applicable_rules.append('Income Validation: Rejected negative income')
    
    @Rule(UserInfo(annual_income=MATCH.income) & (lambda income: income >= 0))
    def valid_income(self, income):
        """Accept valid income and start tax calculation"""
        self.declare(TaxFacts(status='income_validated', income=income))
        self.applicable_rules.append(f'Income Validation: Accepted income of Rs. {income:,.0f}')
    
    # =======================
    # STEP 2: TAX-FREE RELIEF (Current: Rs. 1,800,000 annually)
    # =======================
    
    @Rule(TaxFacts(status='income_validated', income=MATCH.income))
    def apply_tax_free_relief(self, income):
        """Apply tax-free relief of Rs. 1,800,000"""
        tax_free_relief = 1_800_000
        if income <= tax_free_relief:
            self.taxable_income = 0
            self.declare(TaxFacts(status='zero_tax', taxable_income=0, gross_income=income))
            self.applicable_rules.append(f'Tax-Free Relief: Rs. {tax_free_relief:,} applied (Income is within relief)')
            self.explanations['tax_free_relief'] = f'Your annual income of Rs. {income:,.0f} is within the tax-free relief limit of Rs. {tax_free_relief:,}. Therefore, no tax is payable.'
        else:
            self.taxable_income = income - tax_free_relief
            self.declare(TaxFacts(status='relief_applied', taxable_income=self.taxable_income, gross_income=income, tax_free_relief=tax_free_relief))
            self.applicable_rules.append(f'Tax-Free Relief: Rs. {tax_free_relief:,} applied (Taxable income: Rs. {self.taxable_income:,.0f})')
            self.explanations['tax_free_relief'] = f'Gross income: Rs. {income:,.0f}\nLess: Tax-free relief: Rs. {tax_free_relief:,}\nTaxable income: Rs. {self.taxable_income:,.0f}'
    
    # =======================
    # STEP 3: PROGRESSIVE TAX SLAB CALCULATION (YA 2024/2025)
    # Current Tax Slabs (Before April 1, 2025):
    # First Rs. 500,000: 6%
    # Next Rs. 500,000: 12%
    # Next Rs. 500,000: 18%
    # Next Rs. 500,000: 24%
    # Next Rs. 500,000: 30%
    # Balance: 36%
    # =======================
    
    @Rule(TaxFacts(status='zero_tax', taxable_income=0))
    def calculate_zero_tax(self):
        """When income is within tax-free relief"""
        self.final_tax = 0
        self.declare(TaxCalculation(tax_amount=0, calculation_method='zero_tax', status='completed'))
        self.applicable_rules.append('Tax Calculation: No tax (Income within tax-free relief)')
        self.tax_calculation_steps.append({'slab': 'No tax applicable', 'amount': 0, 'rate': '0%'})
        self.explanations['tax_calculation'] = 'Your taxable income is zero, so no tax is payable.'
    
    @Rule(TaxFacts(status='relief_applied', taxable_income=MATCH.taxable_income))
    def calculate_progressive_tax(self, taxable_income):
        """Calculate tax using progressive slab system"""
        self.final_tax = 0
        remaining_income = taxable_income
        
        # Define tax slabs: (upper_limit, rate, description)
        slabs = [
            (500_000, 0.06, 'First Rs. 500,000 @ 6%'),
            (1_000_000, 0.12, 'Next Rs. 500,000 @ 12%'),
            (1_500_000, 0.18, 'Next Rs. 500,000 @ 18%'),
            (2_000_000, 0.24, 'Next Rs. 500,000 @ 24%'),
            (2_500_000, 0.30, 'Next Rs. 500,000 @ 30%'),
            (float('inf'), 0.36, 'Balance @ 36%')
        ]
        
        cumulative = 0
        explanation_details = []
        
        for upper_limit, rate, description in slabs:
            slab_limit = upper_limit - cumulative
            if remaining_income <= 0:
                break
            
            taxable_in_slab = min(remaining_income, slab_limit)
            tax_in_slab = taxable_in_slab * rate
            self.final_tax += tax_in_slab
            
            self.tax_calculation_steps.append({
                'slab': description,
                'amount': taxable_in_slab,
                'rate': f'{rate*100}%',
                'tax': tax_in_slab
            })
            
            explanation_details.append(
                f'{description}: Rs. {taxable_in_slab:,.0f} × {rate*100}% = Rs. {tax_in_slab:,.0f}'
            )
            
            remaining_income -= taxable_in_slab
            cumulative = upper_limit
        
        self.declare(TaxCalculation(
            tax_amount=self.final_tax,
            taxable_income=taxable_income,
            calculation_method='progressive_slab',
            status='completed'
        ))
        
        self.applicable_rules.append(f'Tax Calculation: Progressive slab calculation applied')
        self.explanations['tax_calculation'] = 'Tax Calculation Breakdown:\n' + '\n'.join(explanation_details) + f'\n\nTotal Tax Payable: Rs. {self.final_tax:,.0f}'
    
    # =======================
    # STEP 4: TAX SUMMARY
    # =======================
    
    @Rule(TaxCalculation(status='completed', tax_amount=MATCH.tax, taxable_income=MATCH.taxable_income))
    def generate_tax_summary(self, tax, taxable_income):
        """Generate final tax summary"""
        if taxable_income > 0:
            effective_rate = (tax / taxable_income) * 100 if taxable_income > 0 else 0
        else:
            effective_rate = 0
        
        self.explanations['summary'] = f'''
                TAX CALCULATION SUMMARY
                ========================
                Gross Annual Income: Rs. {taxable_income + 1_800_000:,.0f}
                Less: Tax-Free Relief: Rs. 1,800,000
                Taxable Income: Rs. {taxable_income:,.0f}
                Total Tax Payable: Rs. {tax:,.0f}
                Effective Tax Rate: {effective_rate:.2f}%
                '''
    
    def get_tax_calculation(self):
        """Return calculated tax amount"""
        return self.final_tax
    
    def get_taxable_income(self):
        """Return taxable income after relief"""
        return self.taxable_income
    
    def get_calculation_steps(self):
        """Return detailed calculation steps"""
        return self.tax_calculation_steps
    
    def get_applicable_rules(self):
        """Return list of applicable rules"""
        return self.applicable_rules
    
    def get_explanations(self):
        """Return detailed explanations"""
        return self.explanations
    
    def reset_engine(self):
        """Reset engine for new calculation"""
        self.retract_all()
        self.tax_calculation_steps = []
        self.applicable_rules = []
        self.final_tax = 0
        self.taxable_income = 0
        self.explanations = {}


def calculate_tax(annual_income: float) -> dict:
    """
    Main function to calculate tax for given annual income
    
    Args:
        annual_income: Annual income in Sri Lankan Rupees
    
    Returns:
        Dictionary with tax calculation details
    """
    engine = TaxRulesEngine()
    engine.reset()
    
    try:
        engine.declare(UserInfo(annual_income=annual_income))
        engine.run()
        
        result = {
            'success': True,
            'gross_income': annual_income,
            'taxable_income': engine.get_taxable_income(),
            'tax_payable': engine.get_tax_calculation(),
            'effective_tax_rate': (engine.get_tax_calculation() / annual_income * 100) if annual_income > 0 else 0,
            'calculation_steps': engine.get_calculation_steps(),
            'applicable_rules': engine.get_applicable_rules(),
            'explanations': engine.get_explanations()
        }
    except Exception as e:
        result = {
            'success': False,
            'error': str(e)
        }
    
    return result
