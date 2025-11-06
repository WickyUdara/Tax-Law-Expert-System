# tax_rules_simple.py
# Sri Lankan Income Tax Expert System - Simplified Rule Engine
# No external rule engine library needed - pure Python implementation
# Tax Year 2024/2025

class TaxCalculationEngine:
    """Simple rule-based tax calculation engine"""
    
    def __init__(self):
        self.tax_calculation_steps = []
        self.applicable_rules = []
        self.final_tax = 0
        self.taxable_income = 0
        self.explanations = {}
    
    def calculate_tax(self, annual_income: float) -> dict:
        """
        Calculate tax using simple rule-based logic
        
        Args:
            annual_income: Annual income in Sri Lankan Rupees
        
        Returns:
            Dictionary with tax calculation details
        """
        
        try:
            # Rule 1: Validate income
            if annual_income < 0:
                return {
                    'success': False,
                    'error': 'Income cannot be negative'
                }
            
            self.applicable_rules.append(f'Rule 1 - Income Validation: Accepted income of Rs. {annual_income:,.0f}')
            
            # Rule 2: Apply tax-free relief
            tax_free_relief = 1_200_000
            
            if annual_income <= tax_free_relief:
                self.taxable_income = 0
                self.applicable_rules.append(f'Rule 2 - Tax-Free Relief: Rs. {tax_free_relief:,} applied (Income within relief)')
                self.explanations['tax_free_relief'] = f'Your annual income of Rs. {annual_income:,.0f} is within the tax-free relief limit of Rs. {tax_free_relief:,}. Therefore, no tax is payable.'
                self.final_tax = 0
                self.tax_calculation_steps.append({'slab': 'No tax applicable', 'amount': 0, 'rate': '0%', 'tax': 0})
            else:
                self.taxable_income = annual_income - tax_free_relief
                self.applicable_rules.append(f'Rule 2 - Tax-Free Relief: Rs. {tax_free_relief:,} applied')
                self.explanations['tax_free_relief'] = f'Gross income: Rs. {annual_income:,.0f}\nLess: Tax-free relief: Rs. {tax_free_relief:,}\nTaxable income: Rs. {self.taxable_income:,.0f}'
                
                # Rule 3: Apply progressive tax slabs
                self._apply_progressive_tax()
            
            # Calculate effective tax rate
            effective_rate = 0
            if annual_income > 0:
                effective_rate = (self.final_tax / annual_income) * 100
            
            result = {
                'success': True,
                'gross_income': annual_income,
                'tax_free_relief': tax_free_relief,
                'taxable_income': self.taxable_income,
                'tax_payable': self.final_tax,
                'effective_tax_rate': effective_rate,
                'calculation_steps': self.tax_calculation_steps,
                'applicable_rules': self.applicable_rules,
                'explanations': self.explanations
            }
            
            return result
            
        except Exception as e:
            return {
                'success': False,
                'error': str(e)
            }
    
    def _apply_progressive_tax(self):
        """Apply Rule 3: Progressive tax slab calculation"""
        
        remaining_income = self.taxable_income
        self.final_tax = 0
        
        # Tax slabs for YA 2024/2025
        # Format: (slab_amount, rate, description)
        slabs = [
            (500_000, 0.06, 'First Rs. 500,000 @ 6%'),
            (500_000, 0.12, 'Next Rs. 500,000 @ 12%'),
            (500_000, 0.18, 'Next Rs. 500,000 @ 18%'),
            (500_000, 0.24, 'Next Rs. 500,000 @ 24%'),
            (500_000, 0.30, 'Next Rs. 500,000 @ 30%'),
        ]
        
        explanation_details = []
        
        # Apply each slab
        for slab_amount, rate, description in slabs:
            if remaining_income <= 0:
                break
            
            taxable_in_slab = min(remaining_income, slab_amount)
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
        
        # Apply the highest slab (36%) to any remaining income
        if remaining_income > 0:
            tax_in_slab = remaining_income * 0.36
            self.final_tax += tax_in_slab
            
            self.tax_calculation_steps.append({
                'slab': 'Balance @ 36%',
                'amount': remaining_income,
                'rate': '36%',
                'tax': tax_in_slab
            })
            
            explanation_details.append(
                f'Balance @ 36%: Rs. {remaining_income:,.0f} × 36% = Rs. {tax_in_slab:,.0f}'
            )
        
        self.applicable_rules.append(f'Rule 3 - Progressive Tax: Slabs applied to taxable income')
        self.explanations['tax_calculation'] = 'Tax Calculation Breakdown:\n' + '\n'.join(explanation_details) + f'\n\nTotal Tax Payable: Rs. {self.final_tax:,.0f}'


# Create a global instance
tax_engine = TaxCalculationEngine()

def calculate_tax(annual_income: float) -> dict:
    """Wrapper function for compatibility"""
    engine = TaxCalculationEngine()
    return engine.calculate_tax(annual_income)
