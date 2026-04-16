# 💰 Financial Advisor - AI-Powered Financial Guidance System

A conversational AI-powered financial advisor that provides personalized financial guidance through an intuitive chat interface. Built with Python, OpenAI API, and Flask with both web and CLI interfaces.

## 🚀 Features

### Core Capabilities
- **Conversational Financial Advice** - Ask about budgeting, investing, savings, retirement planning, and more
- **General Financial Guidance** - Budgeting, savings strategies, spending optimization
- **Investment Analysis** - Portfolio recommendations, diversification strategies, asset allocation
- **Retirement Planning** - Projection tools, savings strategies, withdrawal planning
- **Tax Planning** - Tax optimization strategies, deduction opportunities, tax-efficient investing
- **Debt Management** - Loan repayment strategies, credit building, debt consolidation

### Financial Calculators
- **Compound Interest Calculator** - Project investment growth over time
- **Retirement Savings Projection** - Calculate retirement readiness based on current trajectory
- **Loan Payment Calculator** - Calculate monthly payments for mortgages, auto loans, personal loans
- **Emergency Fund Calculator** - Determine emergency fund targets based on expenses

### User Interfaces
- **Web Interface** - Modern, responsive chat UI with integrated financial calculators
- **CLI Interface** - Command-line interface for terminal-based interaction
- **Conversation History** - Maintains context across multiple messages
- **Session Support** - Multiple independent sessions for different users

## 📋 System Requirements

- Python 3.8 or higher
- OpenAI API key (GPT-4 or GPT-3.5-turbo)
- 50MB disk space
- Internet connection

## 🔧 Installation

### 1. Clone or Navigate to Project
```bash
cd "Financial Manager"
```

### 2. Create Virtual Environment (Recommended)

**Windows (PowerShell):**
```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

**Windows (CMD):**
```cmd
python -m venv venv
venv\Scripts\activate.bat
```

**Mac/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Configure API Key

Copy `.env.example` to `.env`:
```bash
cp .env.example .env
```

Edit `.env` and add your OpenAI API key:
```
OPENAI_API_KEY=your-openai-api-key-here
```

**Get your OpenAI API key:**
1. Visit https://platform.openai.com/api-keys
2. Create a new API key
3. Copy it to `.env` file

## 🎯 Usage

### Web Interface (Recommended)

1. **Start the Flask server:**
```bash
python app.py
```

2. **Open in browser:**
```
http://localhost:5000
```

3. **Start chatting:**
   - Type your financial questions in the chat box
   - Press Ctrl+Enter or click Send
   - Use the "Tools" button to access financial calculators
   - Click "Summary" to get a conversation summary
   - Click "Reset" to start a new conversation

### Command Line Interface

1. **Run the CLI:**
```bash
python cli.py
```

2. **Available commands:**
   - Type natural language questions
   - `/calc` - Open financial calculator menu
   - `/summary` - Get conversation summary
   - `/clear` - Clear conversation history
   - `/help` - Show help menu
   - `/exit` - Exit the program

### Example Queries

**Budgeting:**
- "I make $5000 per month. How should I allocate my budget?"
- "What's the 50/30/20 rule for budgeting?"

**Investing:**
- "What's a good portfolio allocation for someone in their 30s?"
- "Should I invest in individual stocks or index funds?"

**Retirement:**
- "I'm 35 and want to retire at 65. How much do I need to save?"
- "What's the 4% rule for retirement withdrawals?"

**Debt:**
- "I have $20,000 in credit card debt. How can I pay it off?"
- "Should I pay off my student loans or invest?"

**General:**
- "How much should I have in an emergency fund?"
- "What are the best ways to build credit?"

## 📊 Project Structure

```
Financial Manager/
├── financial_advisor.py       # Core advisor logic and calculators
├── app.py                      # Flask web server
├── cli.py                      # Command-line interface
├── requirements.txt            # Python dependencies
├── .env.example               # Environment variables template
├── README.md                  # This file
├── templates/
│   └── index.html             # Web interface HTML
└── static/
    ├── app.js                 # Web interface JavaScript
    └── styles.css             # Web interface styling
```

## 🏗️ Architecture

### Backend (Python)
- **FinancialAdvisor** - Main class for conversational AI interactions
  - Uses OpenAI GPT-4 API
  - Maintains conversation history
  - Provides context-aware responses

- **FinancialAnalyzer** - Utility class for financial calculations
  - Compound interest calculations
  - Retirement projections
  - Loan payment analysis
  - Emergency fund calculations

### Frontend (Flask)
- **Web Server** - REST API endpoints
  - `/api/chat` - Send messages and get responses
  - `/api/summary` - Get conversation summary
  - `/api/reset` - Reset conversation
  - `/api/calculate/*` - Financial calculator endpoints

- **Web UI** - Interactive chat interface
  - Real-time chat display
  - Integrated financial calculators
  - Session management
  - Responsive design

## 🔐 Security & Privacy

- Your API key is only stored locally in `.env`
- Conversations are not permanently stored (in-memory only)
- Each session is independent and isolated
- No personal data is logged or transmitted beyond OpenAI API calls
- Use environment variables for sensitive credentials

## ⚙️ Configuration

Edit `.env` to customize:
```
OPENAI_API_KEY=your-key-here
FLASK_PORT=5000              # Port for web server
FLASK_DEBUG=True             # Debug mode (False for production)
```

## 🚨 Troubleshooting

### "OPENAI_API_KEY not found"
- Ensure `.env` file exists in the project directory
- Verify API key is correctly set
- Restart the application after updating `.env`

### "Connection refused" error
- Ensure Flask server is running (`python app.py`)
- Check if port 5000 is available
- Change port in `.env` if 5000 is in use

### Slow responses
- Check internet connection
- Verify OpenAI API is operational
- Consider using GPT-3.5-turbo for faster responses (edit `financial_advisor.py`)

### Module not found errors
- Ensure virtual environment is activated
- Run `pip install -r requirements.txt`
- Check Python version is 3.8+

## 📚 Financial Concepts Covered

The advisor can discuss:
- Asset allocation and diversification
- Dollar-cost averaging
- Tax-loss harvesting
- Expense ratios and index funds
- Emergency fund strategies
- Debt consolidation
- Credit score improvement
- Mortgage strategies
- College savings plans
- Insurance needs analysis
- Estate planning basics
- Inflation impact planning

## ⚖️ Disclaimers

This application provides **educational financial guidance only**. It is not:
- Professional financial advice
- A substitute for a certified financial planner
- Investment advice
- Tax or legal advice

Always consult with a qualified professional before making major financial decisions.

## 🛠️ Development

### To modify the system prompt:
Edit `financial_advisor.py`, method `_build_system_prompt()`

### To add new calculators:
1. Add static method to `FinancialAnalyzer` class
2. Add endpoint to `app.py`
3. Add UI in `static/app.js`

### To customize styling:
Edit `static/styles.css`

## 📦 Dependencies

- **openai** - OpenAI API client
- **flask** - Web framework
- **python-dotenv** - Environment variable management
- **requests** - HTTP library

## 📄 License

This project is provided as-is for educational purposes.

## 🤝 Contributing

To improve the advisor:
1. Test with various financial questions
2. Provide feedback on response quality
3. Suggest new calculators or features
4. Report any issues or errors

## 📞 Support

For issues with:
- **OpenAI API** - Visit https://help.openai.com
- **Flask** - See https://flask.palletsprojects.com
- **Python** - See https://docs.python.org

## 🎓 Learning Resources

- [Personal Finance Basics](https://www.investopedia.com/)
- [Investment Strategy Guide](https://www.bogleheads.org/)
- [Retirement Planning](https://www.ssa.gov/benefits/retirement/)
- [Tax Planning](https://www.irs.gov/)

---

**Created:** 2024 | **Financial Advisor v1.0**
