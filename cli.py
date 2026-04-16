#!/usr/bin/env python3
"""
CLI Interface for Financial Advisor
Run conversational financial advisory from the command line
"""

import sys
import os
from financial_advisor import FinancialAdvisor, FinancialAnalyzer

def print_header():
    """Print welcome header"""
    print("\n" + "="*60)
    print("💰 FINANCIAL ADVISOR - CLI")
    print("="*60)
    print("Ask me anything about your finances!")
    print("\nCommands:")
    print("  /help         - Show available commands")
    print("  /calc         - Show financial calculators")
    print("  /summary      - Get conversation summary")
    print("  /clear        - Clear conversation history")
    print("  /exit         - Exit the program")
    print("="*60 + "\n")

def print_help():
    """Print help menu"""
    print("\n" + "-"*60)
    print("Available Commands:")
    print("-"*60)
    print("/help           - Show this help message")
    print("/calc           - Show financial calculation tools")
    print("/summary        - Get a summary of the conversation")
    print("/clear          - Clear conversation history and start fresh")
    print("/exit or /quit  - Exit the program")
    print("\nTips:")
    print("  - Ask about budgeting, investments, retirement planning, taxes, etc.")
    print("  - Use natural language - I understand conversational questions")
    print("  - For calculations, use the /calc command")
    print("-"*60 + "\n")

def show_calculators():
    """Show available calculators"""
    print("\n" + "-"*60)
    print("💻 Available Financial Calculators:")
    print("-"*60)
    print("\n1. Compound Interest Calculator")
    print("   - Calculate savings growth over time")
    print("   - Example: Principal $10,000 @ 5% for 10 years")
    
    print("\n2. Retirement Projection")
    print("   - Project retirement savings")
    print("   - Factors: Current age, savings, contributions, returns")
    
    print("\n3. Loan Payment Calculator")
    print("   - Calculate monthly loan payments")
    print("   - Works for mortgages, auto loans, personal loans")
    
    print("\n4. Emergency Fund Calculator")
    print("   - Calculate emergency fund target")
    print("   - Standard: 3-6 months of expenses")
    
    print("\nTo use a calculator, respond with the tool number (1-4)")
    print("-"*60 + "\n")

def calculator_menu():
    """Interactive calculator menu"""
    show_calculators()
    choice = input("\nSelect a calculator (1-4) or 'b' to go back: ").strip().lower()
    
    if choice == '1':
        compound_interest_calc()
    elif choice == '2':
        retirement_calc()
    elif choice == '3':
        loan_calc()
    elif choice == '4':
        emergency_fund_calc()
    elif choice == 'b':
        return
    else:
        print("Invalid choice. Returning to chat...")

def compound_interest_calc():
    """Interactive compound interest calculator"""
    print("\n--- Compound Interest Calculator ---")
    try:
        principal = float(input("Principal amount ($): "))
        rate = float(input("Annual interest rate (%): "))
        years = float(input("Investment period (years): "))
        
        result = FinancialAnalyzer.calculate_compound_interest(principal, rate, years)
        
        print("\n📊 Results:")
        print(f"  Principal:        ${result['principal']:,.2f}")
        print(f"  Final Amount:     ${result['final_amount']:,.2f}")
        print(f"  Interest Earned:  ${result['interest_earned']:,.2f}")
        print(f"  Annual Rate:      {result['annual_rate']}%\n")
    except ValueError:
        print("Invalid input. Please enter numbers only.\n")

def retirement_calc():
    """Interactive retirement calculator"""
    print("\n--- Retirement Projection Calculator ---")
    try:
        current_age = int(input("Current age: "))
        retirement_age = int(input("Desired retirement age: "))
        current_savings = float(input("Current retirement savings ($): "))
        annual_contrib = float(input("Annual contribution ($): "))
        annual_return = float(input("Expected annual return (%): "))
        
        result = FinancialAnalyzer.calculate_retirement_savings(
            current_age, retirement_age, current_savings, annual_contrib, annual_return
        )
        
        print("\n📈 Retirement Projection:")
        print(f"  Years to Retirement:     {result['years_to_retirement']}")
        print(f"  Projected Savings:       ${result['projected_savings']:,.2f}")
        print(f"  From Current Savings:    ${result['current_savings_growth']:,.2f}")
        print(f"  From Contributions:      ${result['contributions_growth']:,.2f}\n")
    except ValueError:
        print("Invalid input. Please enter numbers only.\n")

def loan_calc():
    """Interactive loan payment calculator"""
    print("\n--- Loan Payment Calculator ---")
    try:
        principal = float(input("Loan amount ($): "))
        rate = float(input("Annual interest rate (%): "))
        years = int(input("Loan term (years): "))
        
        result = FinancialAnalyzer.calculate_loan_payment(principal, rate, years)
        
        print("\n💳 Loan Payment Breakdown:")
        print(f"  Monthly Payment:  ${result['monthly_payment']:,.2f}")
        print(f"  Loan Term:        {result['loan_term_months']} months")
        print(f"  Total Paid:       ${result['total_paid']:,.2f}")
        print(f"  Total Interest:   ${result['total_interest']:,.2f}\n")
    except ValueError:
        print("Invalid input. Please enter numbers only.\n")

def emergency_fund_calc():
    """Interactive emergency fund calculator"""
    print("\n--- Emergency Fund Calculator ---")
    try:
        monthly_expenses = float(input("Monthly expenses ($): "))
        months = int(input("Months of coverage (default 6): ") or "6")
        
        result = FinancialAnalyzer.calculate_emergency_fund(monthly_expenses, months)
        
        print("\n💰 Emergency Fund Target:")
        print(f"  Monthly Expenses:       ${result['monthly_expenses']:,.2f}")
        print(f"  Months Coverage:        {result['months_coverage']}")
        print(f"  Target Emergency Fund:  ${result['target_emergency_fund']:,.2f}\n")
    except ValueError:
        print("Invalid input. Please enter numbers only.\n")

def main():
    """Main CLI interface"""
    # Check for API key
    if not os.getenv('OPENAI_API_KEY'):
        print("\n❌ ERROR: OPENAI_API_KEY not set!")
        print("Please set your OpenAI API key:")
        print("  Windows (PowerShell): $env:OPENAI_API_KEY='your-key-here'")
        print("  Windows (CMD): set OPENAI_API_KEY=your-key-here")
        print("  Mac/Linux: export OPENAI_API_KEY='your-key-here'")
        sys.exit(1)
    
    print_header()
    
    try:
        # Initialize advisor
        advisor = FinancialAdvisor()
        print("✅ Financial Advisor initialized successfully!")
        print("Type your financial questions or commands below:\n")
        
        while True:
            try:
                user_input = input("You: ").strip()
                
                if not user_input:
                    continue
                
                # Handle commands
                if user_input.lower() in ['/exit', '/quit']:
                    print("\nThank you for using Financial Advisor! Goodbye! 👋\n")
                    break
                elif user_input.lower() == '/help':
                    print_help()
                elif user_input.lower() == '/calc':
                    calculator_menu()
                elif user_input.lower() == '/summary':
                    summary = advisor.get_summary()
                    print(f"\nAdvisor: {summary}\n")
                elif user_input.lower() == '/clear':
                    advisor.reset_conversation()
                    print("✅ Conversation cleared!\n")
                else:
                    # Regular chat message
                    print("\n⏳ Thinking...\n")
                    response = advisor.chat(user_input)
                    print(f"Advisor: {response}\n")
                    
            except KeyboardInterrupt:
                print("\n\nGoodbye! 👋\n")
                break
                
    except Exception as e:
        print(f"\n❌ Error: {str(e)}")
        print("Please ensure:")
        print("  1. Your OPENAI_API_KEY is set correctly")
        print("  2. You have an active internet connection")
        print("  3. Your OpenAI account has available credits")
        sys.exit(1)

if __name__ == '__main__':
    main()
