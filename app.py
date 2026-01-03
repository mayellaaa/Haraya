"""
Flask application for HARAYA system.
Main API and web interface.
"""

from flask import Flask, render_template, request, jsonify
from flask_cors import CORS
from database import DatabaseManager
from preprocessing import TextPreprocessor
from dfa_engine import HarassmentDFA
from response_generator import ResponseGenerator

app = Flask(__name__)
CORS(app)

# Initialize components
db_manager = DatabaseManager()
preprocessor = TextPreprocessor(db_manager)
dfa_engine = HarassmentDFA(db_manager)
response_generator = ResponseGenerator()

@app.route('/')
def index():
    """Main page."""
    return render_template('index.html')

@app.route('/api/analyze', methods=['POST'])
def analyze():
    """Analyze input text for harassment patterns."""
    try:
        data = request.get_json()
        input_text = data.get('text', '').strip()
        
        if not input_text:
            return jsonify({
                'error': 'No text provided'
            }), 400
        
        # Preprocess the input
        preprocessed = preprocessor.preprocess(input_text)
        
        # Process through DFA
        dfa_result = dfa_engine.process_input(preprocessed['all_symbols'])
        
        # Classify the result
        classification = response_generator.classify(dfa_result)
        
        # Generate recommendations
        recommendations = response_generator.generate_recommendations(classification, dfa_result)
        
        # Create report
        report = response_generator.create_report(
            input_text,
            dfa_result,
            classification,
            recommendations
        )
        
        return jsonify({
            'success': True,
            'report': report
        })
    
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/api/health', methods=['GET'])
def health():
    """Health check endpoint."""
    return jsonify({
        'status': 'healthy',
        'system': 'HARAYA'
    })

if __name__ == '__main__':
    app.run(debug=True, port=5000)


