# 🚀 Quick Start Guide

Get the Financial Advisor running in 5 minutes!

## Step 1: Set Up OpenAI API Key

1. Go to https://platform.openai.com/api-keys
2. Create a new API key
3. Copy the key (keep it secret!)

## Step 2: Configure Environment

1. Create a file named `.env` in the `Financial Manager` folder
2. Add one line:
   ```
   OPENAI_API_KEY=sk-your-actual-key-here
   ```
3. Save the file

## Step 3: Install Dependencies

```bash
# Navigate to Financial Manager folder
cd Financial Manager

# Create virtual environment
python -m venv venv

# Activate it
# Windows:
venv\Scripts\activate
# Mac/Linux:
source venv/bin/activate

# Install packages
pip install -r requirements.txt
```

## Step 4: Choose Your Interface

### Option A: Web Interface (Recommended)

```bash
python app.py
```

Then open browser to: http://localhost:5000

### Option B: Command Line Interface

```bash
python cli.py
```

## Step 5: Start Chatting! 💬

Try these questions:

1. **"What's a good emergency fund amount?"**
2. **"How should I invest for retirement?"**
3. **"I have $10,000 to invest. What should I do?"**
4. **"Can you help me create a budget?"**

## Tips & Tricks

✨ **Web Interface Features:**
- 🧮 Click "Tools" for financial calculators
- 📊 Click "Summary" for conversation recap
- 🔄 Click "Reset" to start fresh

✨ **CLI Features:**
- Type `/calc` for calculator menu
- Type `/help` to see all commands
- Type `/summary` for chat recap

## Common Questions

**Q: Is my data secure?**
A: Yes! Only your API key communicates with OpenAI. No data is stored.

**Q: Can I use GPT-3.5 instead of GPT-4?**
A: Yes! Edit line 24 in `financial_advisor.py`: `self.model = "gpt-3.5-turbo"`

**Q: What if I get an API error?**
A: Check your `.env` file and make sure the key is set correctly.

**Q: How do I stop the web server?**
A: Press Ctrl+C in the terminal

## System Requirements

- ✅ Python 3.8+
- ✅ OpenAI API key
- ✅ Internet connection
- ✅ 50MB free space

## File Structure

```
Financial Manager/
├── app.py                 ← Flask server (web interface)
├── cli.py                 ← CLI application
├── financial_advisor.py   ← Core logic
├── requirements.txt       ← Dependencies
├── .env                   ← Your API key (keep secret!)
├── README.md              ← Full documentation
├── templates/
│   └── index.html         ← Web pages
└── static/
    ├── app.js             ← JavaScript
    └── styles.css         ← Styling
```

## Troubleshooting

**"ModuleNotFoundError"**
```bash
pip install -r requirements.txt
```

**"OPENAI_API_KEY not found"**
- Check if `.env` file exists
- Restart the application

**"Connection refused"**
- Make sure `python app.py` is running
- Check that port 5000 is available

## Next Steps

After getting the advisor working:

1. Try the calculator tools
2. Ask multi-part financial questions
3. Request personalized advice
4. Explore different financial topics
5. Create a financial plan together

## Get Help

- 📖 Full README: `README.md`
- 🐛 See errors? Check configuration
- 💡 Feature ideas? Edit the code!

---

**You're all set! 🎉 Start the app and ask your first question!**
