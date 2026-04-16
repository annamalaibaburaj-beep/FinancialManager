"""
Flask web interface for the Financial Advisor
"""
import os
import json
import csv
from flask import Flask, render_template, request, jsonify
from werkzeug.utils import secure_filename
from financial_advisor import FinancialAdvisor, FinancialAnalyzer
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)
app.config['SECRET_KEY'] = 'financial-advisor-secret'
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max file size
app.config['UPLOAD_FOLDER'] = 'uploads'

# Create uploads folder if it doesn't exist
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

# Store advisor instance per session
advisors = {}
user_profiles = {}
income_data_store = {}

def get_advisor(session_id: str) -> FinancialAdvisor:
    """Get or create advisor for session"""
    if session_id not in advisors:
        try:
            advisors[session_id] = FinancialAdvisor()
        except Exception as e:
            print(f"ERROR creating advisor: {e}")
            raise ValueError(f"Failed to initialize Financial Advisor: {str(e)}")
    return advisors[session_id]

def parse_income_file(file):
    """Parse income data from uploaded file (JSON, CSV, or TXT)"""
    try:
        filename = secure_filename(file.filename)
        content = file.read().decode('utf-8')
        income_data = {}
        
        if filename.endswith('.json'):
            income_data = json.loads(content)
        elif filename.endswith('.csv'):
            lines = content.split('\n')
            reader = csv.DictReader(lines)
            for row in reader:
                if row:
                    income_data.update(row)
        else:  # .txt or other
            # Parse key:value pairs
            for line in content.split('\n'):
                if ':' in line:
                    key, value = line.split(':', 1)
                    income_data[key.strip()] = value.strip()
        
        return income_data
    except Exception as e:
        raise ValueError(f"Error parsing file: {str(e)}")

@app.route('/api/register', methods=['POST'])
def register():
    """Register user with profile information"""
    try:
        data = request.json
        session_id = data.get('session_id', 'default')
        profile = data.get('profile', {})
        
        # Store user profile
        user_profiles[session_id] = profile
        advisor = get_advisor(session_id)
        
        # Set user profile context
        if profile:
            advisor.set_user_profile(profile)
        
        return jsonify({
            'status': 'registered',
            'session_id': session_id,
            'profile': profile
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/upload', methods=['POST'])
def upload_income_file():
    """Handle income data file upload"""
    try:
        session_id = request.form.get('session_id', 'default')
        
        if 'file' not in request.files:
            return jsonify({'error': 'No file provided'}), 400
        
        file = request.files['file']
        
        if file.filename == '':
            return jsonify({'error': 'No file selected'}), 400
        
        # Parse the file
        income_data = parse_income_file(file)
        
        # Store income data for session
        income_data_store[session_id] = income_data
        
        return jsonify({
            'status': 'uploaded',
            'session_id': session_id,
            'income_data': income_data,
            'filename': secure_filename(file.filename)
        })
    except Exception as e:
        print(f"ERROR in /api/upload: {e}")
        return jsonify({'error': str(e)}), 500

@app.route('/')
def index():
    """Serve the main chat interface"""
    return render_template('index.html')

@app.route('/api/chat', methods=['POST'])
def chat():
    """Handle chat messages"""
    try:
        data = request.json
        message = data.get('message', '').strip()
        session_id = data.get('session_id', 'default')
        income_data = income_data_store.get(session_id)
        
        if not message:
            return jsonify({'error': 'Empty message'}), 400
        
        advisor = get_advisor(session_id)
        
        # If income data exists, respond ONLY based on that data
        if income_data:
            response = advisor.analyze_income_data(income_data, message)
        else:
            # Otherwise use regular chat
            response = advisor.chat(message)
        
        return jsonify({
            'response': response,
            'session_id': session_id,
            'history_length': len(advisor.conversation_history),
            'has_income_data': income_data is not None
        })
    except Exception as e:
        error_msg = str(e)
        print(f"ERROR in /api/chat: {error_msg}")
        import traceback
        traceback.print_exc()
        
        # Check if it's an API key error
        if 'api_key' in error_msg.lower() or 'authentication' in error_msg.lower():
            return jsonify({
                'error': 'OpenAI API Key Error. Please check your .env file and ensure OPENAI_API_KEY is set correctly.',
                'details': error_msg
            }), 500
        
        return jsonify({'error': error_msg}), 500


@app.route('/api/profile', methods=['GET'])
def get_profile():
    """Get user profile for session"""
    try:
        session_id = request.args.get('session_id', 'default')
        profile = user_profiles.get(session_id, {})
        
        return jsonify({
            'profile': profile,
            'session_id': session_id
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500
@app.route('/api/summary', methods=['GET'])
def summary():
    """Get conversation summary"""
    try:
        session_id = request.args.get('session_id', 'default')
        advisor = get_advisor(session_id)
        summary_text = advisor.get_summary()
        
        return jsonify({
            'summary': summary_text,
            'messages_count': len(advisor.conversation_history)
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/reset', methods=['POST'])
def reset():
    """Reset conversation"""
    try:
        session_id = request.json.get('session_id', 'default')
        if session_id in advisors:
            advisors[session_id].reset_conversation()
        
        return jsonify({'status': 'reset', 'session_id': session_id})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/calculate/compound-interest', methods=['POST'])
def calculate_compound_interest():
    """Calculate compound interest"""
    try:
        data = request.json
        result = FinancialAnalyzer.calculate_compound_interest(
            principal=float(data.get('principal', 0)),
            rate=float(data.get('rate', 0)),
            years=float(data.get('years', 0)),
            compounds=int(data.get('compounds', 12))
        )
        return jsonify(result)
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/calculate/retirement', methods=['POST'])
def calculate_retirement():
    """Calculate retirement savings"""
    try:
        data = request.json
        result = FinancialAnalyzer.calculate_retirement_savings(
            current_age=int(data.get('current_age', 0)),
            retirement_age=int(data.get('retirement_age', 65)),
            current_savings=float(data.get('current_savings', 0)),
            annual_contribution=float(data.get('annual_contribution', 0)),
            annual_return=float(data.get('annual_return', 7))
        )
        return jsonify(result)
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/calculate/loan-payment', methods=['POST'])
def calculate_loan_payment():
    """Calculate loan payment"""
    try:
        data = request.json
        result = FinancialAnalyzer.calculate_loan_payment(
            principal=float(data.get('principal', 0)),
            annual_rate=float(data.get('annual_rate', 0)),
            years=int(data.get('years', 0))
        )
        return jsonify(result)
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/calculate/emergency-fund', methods=['POST'])
def calculate_emergency_fund():
    """Calculate emergency fund"""
    try:
        data = request.json
        result = FinancialAnalyzer.calculate_emergency_fund(
            monthly_expenses=float(data.get('monthly_expenses', 0)),
            months_coverage=int(data.get('months_coverage', 6))
        )
        return jsonify(result)
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/health', methods=['GET'])
def health():
    """Health check endpoint"""
    return jsonify({'status': 'ok', 'service': 'Financial Advisor API'})

if __name__ == '__main__':
    port = int(os.getenv('FLASK_PORT', 5000))
    debug = os.getenv('FLASK_DEBUG', 'False').lower() == 'true'
    app.run(host='0.0.0.0', port=port, debug=debug)
