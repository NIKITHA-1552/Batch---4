"""
API Routes for Document Analyzer
"""
from flask import Blueprint, request, jsonify
from ai_modules.document_analyzer import DocumentAnalyzer
from database import Database
import os

analyzer_bp = Blueprint('analyzer', __name__, url_prefix='/api/analyzer')

analyzer = DocumentAnalyzer()

@analyzer_bp.route('/upload', methods=['POST'])
def upload_document():
    """Upload and analyze document"""
    try:
        if 'file' not in request.files:
            return jsonify({'error': 'No file provided'}), 400
        
        file = request.files['file']
        if file.filename == '':
            return jsonify({'error': 'No file selected'}), 400
        
        # Save file temporarily
        file_path = os.path.join('uploads', file.filename)
        file.save(file_path)
        
        # Determine file type
        file_ext = os.path.splitext(file.filename)[1].lower().lstrip('.')
        
        # Extract text
        text = analyzer.extract_text_from_file(file_path, file_ext)
        
        if isinstance(text, str) and text.startswith('Error'):
            return jsonify({'error': text}), 400
        
        # Generate analysis report
        report = analyzer.generate_analysis_report(text, file.filename)
        
        return jsonify({'success': True, 'report': report}), 200
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@analyzer_bp.route('/analyze', methods=['POST'])
def analyze_text():
    """Analyze text directly"""
    try:
        data = request.json
        text = data.get('text', '')
        
        if not text:
            return jsonify({'error': 'Text is required'}), 400
        
        report = analyzer.generate_analysis_report(text)
        
        return jsonify({'success': True, 'report': report}), 200
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@analyzer_bp.route('/keywords', methods=['POST'])
def extract_keywords():
    """Extract keywords from text"""
    try:
        data = request.json
        text = data.get('text', '')
        num_keywords = data.get('num_keywords', 10)
        
        if not text:
            return jsonify({'error': 'Text is required'}), 400
        
        keywords = analyzer.extract_keywords(text, num_keywords)
        
        return jsonify({'success': True, 'keywords': keywords}), 200
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@analyzer_bp.route('/sentiment', methods=['POST'])
def analyze_sentiment():
    """Analyze sentiment of text"""
    try:
        data = request.json
        text = data.get('text', '')
        
        if not text:
            return jsonify({'error': 'Text is required'}), 400
        
        sentiment = analyzer.analyze_sentiment(text)
        
        return jsonify({'success': True, **sentiment}), 200
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@analyzer_bp.route('/grammar', methods=['POST'])
def check_grammar():
    """Check grammar issues"""
    try:
        data = request.json
        text = data.get('text', '')
        
        if not text:
            return jsonify({'error': 'Text is required'}), 400
        
        grammar_result = analyzer.check_grammar(text)
        
        return jsonify({'success': True, **grammar_result}), 200
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@analyzer_bp.route('/summary', methods=['POST'])
def summarize():
    """Summarize text"""
    try:
        data = request.json
        text = data.get('text', '')
        num_sentences = data.get('num_sentences', 3)
        
        if not text:
            return jsonify({'error': 'Text is required'}), 400
        
        summary = analyzer.summarize_document(text, num_sentences)
        
        return jsonify({'success': True, **summary}), 200
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500
