"""
API Routes for NLP Analysis
"""
from flask import Blueprint, request, jsonify
from ai_modules.sentiment_analyzer import sentiment_analyzer
from ai_modules.grammar_checker import grammar_checker
from ai_modules.keyword_extractor import keyword_extractor
from ai_modules.summarizer import text_summarizer
from ai_modules.translator import translate_text
from database import Database

analysis_bp = Blueprint('analysis', __name__, url_prefix='/api/analyze')

@analysis_bp.route('/sentiment', methods=['POST'])
def analyze_sentiment():
    """Analyze sentiment of text"""
    try:
        data = request.json
        text = data.get('text', '')
        user_id = data.get('user_id')
        
        if not text:
            return jsonify({'error': 'Text is required'}), 400
        
        result = sentiment_analyzer.analyze_comprehensive(text)
        
        if user_id:
            Database.save_history(
                user_id,
                text[:100],
                result['final_sentiment'],
                'sentiment_analysis',
                result
            )
        
        return jsonify({
            'success': True,
            'text': text[:100],
            'sentiment': result
        })
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@analysis_bp.route('/grammar', methods=['POST'])
def check_grammar():
    """Check and correct grammar"""
    try:
        data = request.json
        text = data.get('text', '')
        user_id = data.get('user_id')
        
        if not text:
            return jsonify({'error': 'Text is required'}), 400
        
        if not grammar_checker:
            return jsonify({'error': 'Grammar checker not available'}), 503
        
        result = grammar_checker.suggest_improvements(text)
        
        if user_id:
            Database.save_history(
                user_id,
                text[:100],
                result['corrected_text'],
                'grammar_check',
                {'score': result['grammar_score'], 'errors': len(result['improvements'])}
            )
        
        return jsonify({
            'success': True,
            'analysis': result
        })
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@analysis_bp.route('/keywords', methods=['POST'])
def extract_keywords():
    """Extract keywords from text"""
    try:
        data = request.json
        text = data.get('text', '')
        num_keywords = data.get('num_keywords', 10)
        user_id = data.get('user_id')
        
        if not text:
            return jsonify({'error': 'Text is required'}), 400
        
        result = keyword_extractor.extract_comprehensive(text, num_keywords)
        
        if user_id:
            Database.save_history(
                user_id,
                text[:100],
                str(result['combined_keywords']),
                'keyword_extraction',
                result
            )
        
        return jsonify({
            'success': True,
            'text': text[:100],
            'keywords': result['combined_keywords'],
            'entities': result['entities']['entities'],
            'full_analysis': result
        })
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@analysis_bp.route('/summarize', methods=['POST'])
def summarize():
    """Summarize text"""
    try:
        data = request.json
        text = data.get('text', '')
        summary_ratio = data.get('ratio', 0.33)
        method = data.get('method', 'extractive')  # extractive, bullet_points
        user_id = data.get('user_id')
        
        if not text:
            return jsonify({'error': 'Text is required'}), 400
        
        if method == 'bullet_points':
            result = text_summarizer.bullet_point_summary(text, 5)
            summary_text = '\n'.join(result['bullet_points'])
        else:
            result = text_summarizer.extractive_summary(text)
            summary_text = result['summary']
        
        if user_id:
            Database.save_history(
                user_id,
                text[:100],
                summary_text,
                'text_summarization',
                {'method': method, 'ratio': summary_ratio}
            )
        
        return jsonify({
            'success': True,
            'original_length': len(text),
            'summary_length': len(summary_text),
            'method': method,
            'summary': summary_text,
            'full_analysis': result
        })
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@analysis_bp.route('/comprehensive', methods=['POST'])
def comprehensive_analysis():
    """Perform comprehensive NLP analysis on text"""
    try:
        data = request.json
        text = data.get('text', '')
        user_id = data.get('user_id')
        
        if not text:
            return jsonify({'error': 'Text is required'}), 400
        
        # Run all analyses
        sentiment_result = sentiment_analyzer.analyze_comprehensive(text)
        keywords_result = keyword_extractor.extract_comprehensive(text)
        summary_result = text_summarizer.extractive_summary(text, 3)
        
        grammar_result = None
        if grammar_checker:
            grammar_result = grammar_checker.suggest_improvements(text)
        
        if user_id:
            Database.save_history(
                user_id,
                text[:100],
                'Comprehensive analysis completed',
                'full_analysis',
                {
                    'sentiment': sentiment_result['final_sentiment'],
                    'keywords': keywords_result['combined_keywords'][:5],
                    'grammar_score': grammar_result['grammar_score'] if grammar_result else 'N/A'
                }
            )
        
        return jsonify({
            'success': True,
            'text_length': len(text),
            'word_count': len(text.split()),
            'sentiment': sentiment_result,
            'keywords': keywords_result['combined_keywords'][:10],
            'entities': keywords_result['entities']['entities'],
            'summary': summary_result['summary'],
            'grammar': grammar_result,
            'timestamp': Database.db.admin.command('serverStatus')['localTime'] if Database.db else None
        })
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@analysis_bp.route('/translate', methods=['POST'])
def translate():

    data = request.get_json()

    text = data.get('text')
    language = data.get('language')

    if not text:
        return jsonify({
            "success": False,
            "error": "No text provided"
        })

    translated = translate_text(text, language)

    return jsonify({
        "success": True,
        "translated_text": translated
    })
