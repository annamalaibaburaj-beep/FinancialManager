#!/bin/bash
# Financial Advisor - Quick Start Script for Mac/Linux

cd "$(dirname "$0")"

echo ""
echo "============================================"
echo "  Financial Advisor - Quick Start"
echo "============================================"
echo ""

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv venv
fi

# Activate virtual environment
echo "Activating virtual environment..."
source venv/bin/activate

# Check if requirements are installed
pip show flask > /dev/null 2>&1
if [ $? -ne 0 ]; then
    echo "Installing dependencies..."
    pip install -r requirements.txt
fi

# Check for .env file
if [ ! -f ".env" ]; then
    echo ""
    echo "WARNING: .env file not found!"
    echo "Please create .env file with your OpenAI API key:"
    echo ""
    echo "OPENAI_API_KEY=your-api-key-here"
    echo ""
fi

# Ask user which interface to run
echo ""
echo "Choose interface:"
echo "1 - Web Interface (http://localhost:5000)"
echo "2 - Command Line Interface"
echo ""
read -p "Enter your choice (1 or 2): " choice

case $choice in
    1)
        echo ""
        echo "Starting Financial Advisor Web Interface..."
        if command -v open &> /dev/null; then
            open http://localhost:5000
        fi
        python app.py
        ;;
    2)
        echo ""
        echo "Starting Financial Advisor CLI..."
        python cli.py
        ;;
    *)
        echo "Invalid choice. Exiting."
        exit 1
        ;;
esac
