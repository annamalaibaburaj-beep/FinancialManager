"""
Financial Advisor - Conversational AI-powered financial guidance system
"""
import os
from typing import Optional, List, Dict
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

class FinancialAdvisor:
    """Main Financial Advisor class for conversational interactions"""
    
    def __init__(self, api_key: Optional[str] = None, demo_mode: bool = False):
        """Initialize the Financial Advisor with OpenAI API"""
        self.demo_mode = demo_mode
        self.api_key = api_key or os.getenv('OPENAI_API_KEY')
        self.user_profile = {}
        self.client = None
        
        # Check if API key is valid (not the placeholder)
        if self.api_key and 'your-openai-api-key-here' not in self.api_key.lower():
            try:
                # Initialize OpenAI client with just the API key
                self.client = OpenAI(api_key=self.api_key)
                self.demo_mode = False
                print("✅ Using OpenAI API - LLM Analysis Enabled")
            except Exception as e:
                print(f"⚠️ API Key Error: {e}")
                print(f"   API Key format: {self.api_key[:20]}...")
                print(f"   Falling back to DEMO mode")
                self.demo_mode = True
                self.client = None
        else:
            print("⚠️ No valid OpenAI API key found. Running in DEMO mode")
            self.demo_mode = True
            self.client = None
        
        self.model = "gpt-4"
        self.conversation_history = []
        self.system_prompt = self._build_system_prompt()
    
    def _build_system_prompt(self) -> str:
        """Build the system prompt for the financial advisor"""
        base_prompt = """You are an expert financial advisor with deep knowledge in:
- Personal budgeting and financial planning
- Investment strategies and portfolio analysis
- Tax planning and optimization
- Retirement planning and savings strategies
- Debt management and credit
- Real estate and mortgages
- Insurance planning
- Estate planning

You provide comprehensive, personalized financial advice based on user circumstances. You:
1. Ask clarifying questions to understand the user's financial situation
2. Provide evidence-based recommendations
3. Consider risk tolerance and financial goals
4. Offer multiple options when appropriate
5. Explain complex financial concepts in simple terms
6. Always suggest consulting with a professional before major decisions
7. Maintain ethical standards and provide unbiased advice

Guidelines:
- Be conversational and empathetic
- Ask about specific financial situations before giving advice
- Provide concrete examples and scenarios
- Track key financial information shared in the conversation
- Offer holistic financial planning perspective
- Suggest emergency funds as baseline (3-6 months expenses)
- Recommend goal-based planning and tracking

DISCLAIMER: This is educational financial guidance, not professional financial advice."""
        
        # Add personalized context if user profile exists
        if self.user_profile:
            profile_context = f"""

USER PROFILE (use this to personalize advice):
- Name: {self.user_profile.get('fullName', 'User')}
- Age: {self.user_profile.get('age', 'Not specified')}
- Industry: {self.user_profile.get('industry', 'Not specified')}
- Monthly Income Range: {self.user_profile.get('incomeRange', 'Not specified')}

Personalize all recommendations based on this profile. Consider:
- Age-appropriate investment strategies (younger = more risk tolerance)
- Industry-specific financial concerns
- Income-level appropriate solutions
- Career progression opportunities in their field"""
            return base_prompt + profile_context
        
        return base_prompt
    
    def _analyze_with_llm(self, income_data: Dict, user_query: str = None) -> str:
        """Use LLM to analyze income data intelligently"""
        try:
            # Check if client is available and demo mode is off
            if self.demo_mode or not self.client:
                print("ℹ️  LLM not available, using template analysis")
                return None  # Fallback to template
            
            print("🤖 Using LLM for income analysis...")
            
            # Prepare income data summary for LLM
            income_summary = f"""
Analyze this financial profile comprehensively:
- Annual Salary: ${income_data.get('annual_salary', 0):,}
- Monthly Income: ${income_data.get('monthly_income', 0):,}
- Annual Bonus: ${income_data.get('bonus', 0):,}
- Side Income: ${income_data.get('side_income', 0):,}
- Current Savings: ${income_data.get('current_savings', 0):,}
- Monthly Expenses: ${income_data.get('expenses_monthly', 0):,}
- Total Debt: ${income_data.get('debt_amount', 0):,}
- Debt Interest Rate: {income_data.get('debt_interest_rate', 0)}%
- Savings Rate: {income_data.get('savings_rate', 0)}%
- Employment Type: {income_data.get('employment_type', 'Not specified')}
- Industry: {income_data.get('industry', 'Not specified')}
- Years of Experience: {income_data.get('years_experience', 0)}

User Question/Context: {user_query or "Provide comprehensive financial analysis"}

Please provide:
1. Overall Financial Health Assessment (with specific ratings)
2. Key Financial Metrics Analysis (emergency fund, debt-to-income, savings rate)
3. Detailed Action Items (5-7 specific, numbered steps with timelines)
4. Risk Areas & Warnings (what needs immediate attention)
5. Growth Opportunities (how to increase income/savings)
6. Investment Strategy Recommendations
7. 90-Day Action Plan (quick wins for first 3 months)

Format with clear sections, emojis, and professional tone. Be specific with numbers and timelines.
"""
            
            # Call OpenAI API
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {
                        "role": "system",
                        "content": """You are an expert financial advisor analyzing detailed income and expense data. 
Provide comprehensive, actionable financial analysis with specific numbers, percentages, and timelines. 
Be professional, detailed, and include practical implementation steps."""
                    },
                    {
                        "role": "user",
                        "content": income_summary
                    }
                ],
                temperature=0.7,
                max_tokens=2500
            )
            
            analysis = response.choices[0].message.content
            
            # Add header indicating LLM analysis
            analysis = "📊 **AI-POWERED FINANCIAL ANALYSIS (GPT-4)**\n\n" + analysis
            
            print("✅ LLM analysis completed successfully")
            return analysis
            
        except Exception as e:
            print(f"⚠️ LLM Analysis Error: {e}")
            print(f"   Falling back to template analysis")
            return None
    
    def analyze_income_data(self, income_data: Dict, user_query: str = None) -> str:
        """Analyze uploaded income data using LLM with template fallback"""
        if not income_data:
            return "No income data provided."
        
        # Try LLM analysis first
        llm_analysis = self._analyze_with_llm(income_data, user_query)
        if llm_analysis:
            return llm_analysis
        
        # Fallback to template-based analysis
        return self._analyze_template_based(income_data, user_query)
    
    def _analyze_template_based(self, income_data: Dict, user_query: str = None) -> str:
        """Template-based analysis (fallback when LLM is unavailable)"""
        analysis = "📊 **COMPREHENSIVE INCOME & FINANCIAL ANALYSIS** (Template-Based)\n\n"
        if not income_data:
            return "No income data provided."
        
        analysis = "📊 **COMPREHENSIVE INCOME & FINANCIAL ANALYSIS**\n\n"
        
        # Basic Income Summary
        analysis += "## 💰 Income Summary\n"
        annual_salary = income_data.get('annual_salary')
        monthly_income = income_data.get('monthly_income')
        bonus = income_data.get('bonus')
        side_income = income_data.get('side_income')
        
        if annual_salary:
            analysis += f"• **Annual Salary:** ${annual_salary:,}\n"
        if monthly_income:
            analysis += f"• **Monthly Income:** ${monthly_income:,}\n"
        if bonus:
            analysis += f"• **Annual Bonus:** ${bonus:,}\n"
        if side_income:
            analysis += f"• **Side Income:** ${side_income:,}\n"
        
        # Total Income Calculation
        total_monthly = 0
        if monthly_income:
            total_monthly = monthly_income
        if bonus and annual_salary:
            total_monthly += (bonus / 12)
        if side_income:
            total_monthly += side_income
        
        if total_monthly:
            analysis += f"\n**Total Monthly Income: ${total_monthly:,.2f}**\n"
        
        # Savings Analysis
        analysis += "\n## 💳 Savings & Expenses\n"
        expenses_monthly = income_data.get('expenses_monthly')
        current_savings = income_data.get('current_savings')
        savings_rate = income_data.get('savings_rate')
        
        if expenses_monthly:
            analysis += f"• **Monthly Expenses:** ${expenses_monthly:,}\n"
            if total_monthly:
                monthly_surplus = total_monthly - expenses_monthly
                analysis += f"• **Monthly Surplus:** ${monthly_surplus:,.2f}\n"
                surplus_percentage = (monthly_surplus / total_monthly) * 100
                analysis += f"• **Available for Savings:** {surplus_percentage:.1f}% of income\n"
        if current_savings:
            analysis += f"• **Current Savings:** ${current_savings:,}\n"
        if savings_rate:
            analysis += f"• **Current Savings Rate:** {savings_rate}%\n"
        
        # Debt Analysis
        analysis += "\n## 📋 Debt Information\n"
        debt_amount = income_data.get('debt_amount')
        debt_interest_rate = income_data.get('debt_interest_rate')
        
        if debt_amount:
            analysis += f"• **Total Debt:** ${debt_amount:,}\n"
        if debt_interest_rate:
            analysis += f"• **Interest Rate:** {debt_interest_rate}%\n"
        if debt_amount and expenses_monthly and total_monthly:
            debt_to_income = (debt_amount / (total_monthly * 12)) * 100
            analysis += f"• **Debt-to-Income Ratio:** {debt_to_income:.1f}%\n"
            if debt_amount and total_monthly:
                monthly_debt_payments = debt_amount / 60  # Assume 5-year payoff
                analysis += f"• **Estimated Monthly Payment (60 months):** ${monthly_debt_payments:,.2f}\n"
        
        # Employment Info
        analysis += "\n## 👔 Employment Profile\n"
        if income_data.get('employment_type'):
            analysis += f"• **Employment Type:** {income_data.get('employment_type')}\n"
        if income_data.get('industry'):
            analysis += f"• **Industry:** {income_data.get('industry')}\n"
        if income_data.get('years_experience'):
            analysis += f"• **Years of Experience:** {income_data.get('years_experience')}\n"
        
        # Financial Health Assessment
        analysis += "\n## 🏥 Financial Health Assessment\n"
        health_status = []
        
        if current_savings and expenses_monthly:
            emergency_fund_months = current_savings / expenses_monthly
            if emergency_fund_months < 3:
                analysis += f"⚠️ **Emergency Fund Status:** {emergency_fund_months:.1f} months (BELOW RECOMMENDED)\n"
                analysis += "   Goal: 3-6 months of expenses\n"
                health_status.append("low_emergency_fund")
            elif emergency_fund_months < 6:
                analysis += f"✅ **Emergency Fund Status:** {emergency_fund_months:.1f} months (GOOD)\n"
            else:
                analysis += f"✅ **Emergency Fund Status:** {emergency_fund_months:.1f} months (EXCELLENT)\n"
        
        if debt_amount and total_monthly:
            monthly_debt_ratio = (debt_amount / (total_monthly * 12)) * 100
            if monthly_debt_ratio > 40:
                analysis += f"⚠️ **Debt Ratio:** {monthly_debt_ratio:.1f}% of annual income (HIGH)\n"
                health_status.append("high_debt")
            elif monthly_debt_ratio > 20:
                analysis += f"📌 **Debt Ratio:** {monthly_debt_ratio:.1f}% of annual income (MODERATE)\n"
            else:
                analysis += f"✅ **Debt Ratio:** {monthly_debt_ratio:.1f}% of annual income (HEALTHY)\n"
        
        if savings_rate:
            if savings_rate < 10:
                analysis += f"📌 **Savings Rate:** {savings_rate}% (BELOW RECOMMENDED)\n"
                health_status.append("low_savings_rate")
            elif savings_rate < 20:
                analysis += f"✅ **Savings Rate:** {savings_rate}% (GOOD)\n"
            else:
                analysis += f"✅ **Savings Rate:** {savings_rate}% (EXCELLENT)\n"
        
        # Detailed Action Items
        analysis += "\n## 📋 ACTION ITEMS & IMPLEMENTATION STEPS\n\n"
        
        action_items = []
        
        # Action 1: Emergency Fund
        if current_savings and expenses_monthly:
            emergency_fund_months = current_savings / expenses_monthly
            if emergency_fund_months < 6:
                target_emergency = expenses_monthly * 6
                remaining = target_emergency - current_savings
                analysis += "### 1️⃣ PRIORITY: Build Emergency Fund\n"
                analysis += f"   **Current Status:** ${current_savings:,} ({emergency_fund_months:.1f} months)\n"
                analysis += f"   **Target:** ${target_emergency:,} (6 months)\n"
                analysis += f"   **Amount Needed:** ${remaining:,.2f}\n"
                analysis += f"   **Timeline:** {remaining / monthly_surplus:.0f} months (if saving ${monthly_surplus:,.2f}/month)\n"
                analysis += "   **Steps:**\n"
                analysis += f"      • Set up automatic transfer of ${monthly_surplus * 0.5:,.2f}/month to savings\n"
                analysis += "      • Use high-yield savings account (currently 4-5% APY)\n"
                analysis += f"      • Target completion date: {(remaining / (monthly_surplus * 0.5) / 12):.1f} years from now\n\n"
        
        # Action 2: Debt Repayment
        if debt_amount and total_monthly:
            analysis += "### 2️⃣ DEBT REDUCTION STRATEGY\n"
            analysis += f"   **Total Debt:** ${debt_amount:,}\n"
            if debt_interest_rate:
                monthly_interest = debt_amount * (debt_interest_rate / 100 / 12)
                analysis += f"   **Monthly Interest Cost:** ${monthly_interest:,.2f}\n"
            analysis += "   **Steps:**\n"
            analysis += f"      • Allocate 30-50% of surplus (${(monthly_surplus * 0.3):,.2f}-${(monthly_surplus * 0.5):,.2f}/month) to debt\n"
            if debt_interest_rate and debt_interest_rate > 5:
                analysis += "      • PRIORITY: High interest debt (>5%) - use Avalanche method\n"
            else:
                analysis += "      • Use Snowball method: Pay smallest balances first\n"
            analysis += f"      • Estimated payoff time: {(debt_amount / (monthly_surplus * 0.4)):.0f} months (~{(debt_amount / (monthly_surplus * 0.4) / 12):.1f} years)\n\n"
        
        # Action 3: Savings & Investment
        if total_monthly and monthly_surplus:
            analysis += "### 3️⃣ SAVINGS & INVESTMENT PLAN\n"
            available_after_debt = monthly_surplus * 0.5
            analysis += f"   **Monthly Amount to Allocate:** ${available_after_debt:,.2f}\n"
            analysis += "   **Distribution Strategy:**\n"
            analysis += f"      • Emergency Fund: ${available_after_debt * 0.3:,.2f} (until 6-month target)\n"
            analysis += f"      • Retirement/Investments: ${available_after_debt * 0.4:,.2f}\n"
            analysis += f"      • Short-term Goals: ${available_after_debt * 0.3:,.2f}\n"
            analysis += "   **Steps:**\n"
            analysis += "      • Enroll in 401(k) (aim for at least 6-10% contribution)\n"
            analysis += "      • Take advantage of employer matching (if available)\n"
            analysis += "      • Diversify: 70% stocks, 25% bonds, 5% cash\n"
            analysis += "      • Use index funds for low-cost diversification\n\n"
        
        # Action 4: Income Growth
        if income_data.get('years_experience'):
            analysis += "### 4️⃣ INCOME OPTIMIZATION\n"
            analysis += f"   **Current Experience Level:** {income_data.get('years_experience')} years\n"
            analysis += "   **Steps:**\n"
            analysis += "      • Review salary benchmarks for your role and industry\n"
            analysis += "      • Schedule annual performance review conversations\n"
            analysis += "      • Target 3-5% annual raise (inflation + performance)\n"
            if income_data.get('side_income'):
                analysis += f"      • Expand side income to ${side_income * 1.5:,.2f} (50% increase)\n"
            else:
                analysis += "      • Develop side income streams (consulting, freelancing, etc.)\n"
            analysis += "      • Invest in skills training/certifications\n\n"
        
        # Action 5: Financial Review
        analysis += "### 5️⃣ ONGOING FINANCIAL MANAGEMENT\n"
        analysis += "   **Monthly Tasks:**\n"
        analysis += "      • Review spending against budget\n"
        analysis += "      • Check investment performance\n"
        analysis += "      • Monitor debt payoff progress\n"
        analysis += "   **Quarterly Tasks:**\n"
        analysis += "      • Rebalance investment portfolio\n"
        analysis += "      • Review and adjust action items\n"
        analysis += "      • Track net worth growth\n"
        analysis += "   **Annual Tasks:**\n"
        analysis += "      • Complete tax planning review\n"
        analysis += "      • Reassess insurance coverage\n"
        analysis += "      • Update financial goals and targets\n\n"
        
        # Summary Recommendation
        analysis += "## 🎯 Overall Recommendation\n"
        analysis += "Your financial profile indicates: **"
        if not health_status:
            analysis += "STRONG - Maintain current trajectory**\n\n"
            analysis += "✅ You're in good financial shape. Focus on:\n"
            analysis += "   • Maximizing investments for long-term wealth\n"
            analysis += "   • Continuing consistent savings\n"
            analysis += "   • Growing income through career advancement\n"
        elif len(health_status) == 1:
            analysis += "GOOD - Address one key area**\n\n"
            if "low_emergency_fund" in health_status:
                analysis += "⚠️ Priority: Build emergency fund to 6 months\n"
            elif "high_debt" in health_status:
                analysis += "⚠️ Priority: Create debt reduction plan\n"
            elif "low_savings_rate" in health_status:
                analysis += "⚠️ Priority: Increase savings to 15-20% of income\n"
        else:
            analysis += "NEEDS ATTENTION - Multiple areas to improve**\n\n"
            analysis += "⚠️ Prioritized action sequence:\n"
            if "low_emergency_fund" in health_status:
                analysis += "   1. Build emergency fund to 3 months\n"
            if "high_debt" in health_status:
                analysis += "   2. Create aggressive debt payoff plan\n"
            if "low_savings_rate" in health_status:
                analysis += "   3. Increase savings percentage\n"
        
        analysis += "\n---\n**Next Step:** Take action on your top priority from the Action Items above. Start with just one item this week.\n"
        
        return analysis
    
    def chat(self, user_message: str) -> str:
        """Send a message to the advisor and get a response"""
        # Add user message to history
        self.conversation_history.append({
            "role": "user",
            "content": user_message
        })
        
        if self.demo_mode:
            return self._get_demo_response(user_message)
        
        try:
            # Get response from OpenAI
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": self.system_prompt},
                    *self.conversation_history
                ],
                temperature=0.7,
                max_tokens=1500
            )
            
            # Extract assistant message
            assistant_message = response.choices[0].message.content
            
            # Add to history
            self.conversation_history.append({
                "role": "assistant",
                "content": assistant_message
            })
            
            return assistant_message
            
        except Exception as e:
            error_msg = f"Error communicating with OpenAI: {str(e)}"
            print(f"ERROR: {error_msg}")
            return error_msg
    
    def _get_demo_response(self, user_message: str) -> str:
        """Generate demo responses without OpenAI API"""
        message = user_message.lower()
        
        demo_responses = {
            'budget': """📊 **Budget Planning Guide**
            
For effective budgeting, follow these steps:
1. **Track Income** - Document all monthly income sources
2. **Calculate Fixed Expenses** - Rent, utilities, insurance
3. **Plaif self.demo_mode:
            # Simple count-based summary for demo mode
            return f"Conversation has {len(self.conversation_history)} messages. Topics discussed: {', '.join([msg.get('content', '')[:30] + '...' for msg in self.conversation_history[-4:] if msg.get('role') == 'user'])}"
        
        n Variable Expenses** - Food, transportation, entertainment
4. **Apply 50/30/20 Rule:**
   - 50% for needs (housing, food, utilities)
   - 30% for wants (entertainment, dining out)
   - 20% for savings and debt repayment

**Key Suggestions:**
• Use budgeting apps (YNAB, Mint, EveryDollar)
• Review spending monthly
• Adjust categories as needed
• Build an emergency fund first

**Demo Mode Note:** To get personalized AI advice, please add your OpenAI API key to the .env file.""",
            
            'invest': """📈 **Investment Overview**

Key Investment Principles:
1. **Diversification** - Spread investments across asset classes
2. **Time Horizon** - Longer horizons allow more risk
3. **Risk Tolerance** - Match investments to your comfort level
4. **Common Options:**
   - Index Funds (low cost, diversified)
   - Individual Stocks (higher risk, higher potential)
   - Bonds (lower risk, lower returns)
   - ETFs (diversified, tax efficient)

**Recommended Strategy:**
• New investors: Start with index funds
• Diversify across stocks, bonds, real estate
• Dollar-cost averaging (invest fixed amount regularly)
• Review annually

**Disclaimer:** This is educational guidance only. Consult a financial advisor before investing.

**Demo Mode Note:** Full AI analysis available with a valid OpenAI API key.""",
            
            'retire': """🎯 **Retirement Planning Basics**

Key Steps:
1. **Assess Current Situation** - Savings, age, desired retirement age
2. **Calculate Target** - Estimate annual retirement expenses × 25
3. **Develop Strategy** - Maximize 401(k), IRA, investments
4. **Rules of Thumb:**
   - 4% rule: Safe withdrawal rate in retirement
   - Need 70-80% of pre-retirement income
   - Start early for compound growth

**Savings Vehicles:**
• 401(k) - Employer-sponsored (up to $23,500/year in 2024)
• IRA - Individual (Traditional or Roth)
• Taxable brokerage account

**Quick Estimate:**
At 7% annual returns, $10,000/year for 30 years = ~$1.1M

**Demo Mode Note:** Use our Retirement Calculator tool for detailed projections!""",
            
            'save': """💰 **Savings Strategies**

Smart Savings Plan:
1. **Emergency Fund First** - Target 3-6 months expenses
2. **Automate Savings** - Set up automatic transfers
3. **High-Yield Savings** - Currently 4-5% APY
4. **Progressive Goals:**
   - Month 1-3: Emergency fund (1 month)
   - Month 4-12: Full emergency fund (6 months)
   - Month 13+: Invest additional savings

**Strategies:**
• Challenge yourself to save 10% of income
• Use savings apps (Acorns, Digit)
• Reduce expenses before increasing savings
• Track savings progress monthly

**Savings Goal Calculator Available** - Click Tools to use it!

**Demo Mode Note:** Full personalized strategies with your complete financial picture when using a real API key.""",
            
            'debt': """💳 **Debt Management Guide**

Action Plan:
1. **List All Debts** - Total balance, interest rates, minimums
2. **Choose Strategy:**
   - Snowball: Pay smallest first (psychological wins)
   - Avalanche: Pay highest rate first (saves money)
3. **Increase Payments** - Even small extra amounts help

**Key Numbers:**
• Credit cards (18-25% APR) - Priority to pay off
• Auto loans (3-7% APR) - Medium priority
• Mortgages (3-7% APR) - Lower priority
• Student loans (4-8% APR) - Consider refinancing

**Debt Impact on Life:**
• High debt = higher stress, lower credit score
• Each 10% debt reduction = improved credit score
• Freeing credit improves financial flexibility

**Recommendation:** Use our Loan Calculator to see payoff scenarios!

**Demo Mode Note:** Get detailed personalized debt strategies with a real API key."""
        }
        
        # Find best matching response
        response = None
        for key, value in demo_responses.items():
            if key in message:
                response = value
                break
        
        # Default response if no match
        if not response:
            response = """👋 **Welcome to Financial Advisor (Demo Mode)**

I'm in demo mode because no valid OpenAI API key is configured.

**Available Demo Topics:**
• budget - Learn budgeting strategies
• invest - Investment overview
• retire - Retirement planning
• save - Savings strategies
• debt - Debt management

**To Enable Full AI Features:**
1. Get an API key: https://platform.openai.com/api-keys
2. Edit .env file and set: OPENAI_API_KEY=sk-your-actual-key
3. Restart the app

**Available Tools:**
✅ Calculator Tools Work (Retirement, Loans, etc.)
✅ Budget Planning Templates
✅ Financial Education
❌ Personalized AI Analysis (needs API key)

What would you like to know about?"""
    
    def set_user_profile(self, profile: Dict):
        """Set user profile and update system prompt"""
        self.user_profile = profile
        self.system_prompt = self._build_system_prompt()
    
    def get_conversation_history(self) -> List[Dict]:
        """Get the full conversation history"""
        return self.conversation_history.copy()
    
    def reset_conversation(self):
        """Reset the conversation history for a new session"""
        self.conversation_history = []
    
    def get_summary(self) -> str:
        """Get a brief summary of the conversation so far"""
        if not self.conversation_history:
            return "No conversation yet."
        
        # Use last few exchanges to create summary
        summary_messages = [
            {"role": "system", "content": "Summarize the financial advice and key points discussed briefly in 2-3 sentences."},
            *self.conversation_history[-6:]  # Last 3 exchanges
        ]
        
        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=summary_messages,
                temperature=0.5,
                max_tokens=300
            )
            return response.choices[0].message.content
        except:
            return f"Conversation has {len(self.conversation_history)} messages."


class FinancialAnalyzer:
    """Utility class for financial calculations and analysis"""
    
    @staticmethod
    def calculate_compound_interest(principal: float, rate: float, years: float, compounds: int = 12) -> Dict:
        """Calculate compound interest"""
        amount = principal * (1 + rate / 100 / compounds) ** (compounds * years)
        interest_earned = amount - principal
        return {
            "principal": principal,
            "final_amount": round(amount, 2),
            "interest_earned": round(interest_earned, 2),
            "annual_rate": rate
        }
    
    @staticmethod
    def calculate_retirement_savings(current_age: int, retirement_age: int, current_savings: float, 
                                    annual_contribution: float, annual_return: float) -> Dict:
        """Calculate retirement savings projection"""
        years = retirement_age - current_age
        result = FinancialAnalyzer.calculate_compound_interest(
            current_savings, annual_return, years, 1
        )
        
        # Add contribution growth
        contributions_growth = FinancialAnalyzer.calculate_compound_interest(
            annual_contribution * years/2, annual_return, years/2, 1
        )
        
        total = result["final_amount"] + contributions_growth["final_amount"]
        
        return {
            "years_to_retirement": years,
            "projected_savings": round(total, 2),
            "current_savings_growth": round(result["final_amount"], 2),
            "contributions_growth": round(contributions_growth["final_amount"], 2)
        }
    
    @staticmethod
    def calculate_loan_payment(principal: float, annual_rate: float, years: int) -> Dict:
        """Calculate monthly loan payments"""
        monthly_rate = annual_rate / 100 / 12
        num_payments = years * 12
        
        if monthly_rate == 0:
            monthly_payment = principal / num_payments
        else:
            monthly_payment = principal * (monthly_rate * (1 + monthly_rate) ** num_payments) / \
                            ((1 + monthly_rate) ** num_payments - 1)
        
        total_paid = monthly_payment * num_payments
        total_interest = total_paid - principal
        
        return {
            "monthly_payment": round(monthly_payment, 2),
            "total_paid": round(total_paid, 2),
            "total_interest": round(total_interest, 2),
            "loan_term_months": num_payments
        }
    
    @staticmethod
    def calculate_emergency_fund(monthly_expenses: float, months_coverage: int = 6) -> Dict:
        """Calculate recommended emergency fund"""
        fund_target = monthly_expenses * months_coverage
        return {
            "monthly_expenses": monthly_expenses,
            "months_coverage": months_coverage,
            "target_emergency_fund": round(fund_target, 2)
        }
