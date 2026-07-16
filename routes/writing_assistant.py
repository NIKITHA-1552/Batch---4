"""
API Routes for Writing Assistant
"""
from flask import Blueprint, request, jsonify
from ai_modules.writing_assistant import WritingAssistant
from database import Database

writing_bp = Blueprint('writing', __name__, url_prefix='/api/writing')

writer = WritingAssistant()

@writing_bp.route('/improve', methods=['POST'])
def improve_sentence():
    """Improve sentence quality"""
    try:
        data = request.json
        text = data.get('text', '')
        
        if not text:
            return jsonify({'error': 'Text is required'}), 400
        
        result = writer.improve_sentence_quality(text)
        return jsonify({'success': True, **result}), 200
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@writing_bp.route('/professional', methods=['POST'])
def rewrite_professional():
    """Rewrite text in professional tone"""
    try:
        data = request.json
        text = data.get('text', '')
        
        if not text:
            return jsonify({'error': 'Text is required'}), 400
        
        result = writer.rewrite_professional(text)
        return jsonify({'success': True, **result}), 200
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@writing_bp.route('/casual', methods=['POST'])
def rewrite_casual():
    """Rewrite text in casual tone"""
    try:
        data = request.json
        text = data.get('text', '')
        
        if not text:
            return jsonify({'error': 'Text is required'}), 400
        
        result = writer.rewrite_casual(text)
        return jsonify({'success': True, **result}), 200
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@writing_bp.route('/simplify', methods=['POST'])
def simplify():
    """Simplify complex text"""
    try:
        data = request.json
        text = data.get('text', '')
        
        if not text:
            return jsonify({'error': 'Text is required'}), 400
        
        result = writer.simplify_text(text)
        return jsonify({'success': True, **result}), 200
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@writing_bp.route('/expand', methods=['POST'])
def expand():
    """Expand short content"""
    try:
        data = request.json
        text = data.get('text', '')
        
        if not text:
            return jsonify({'error': 'Text is required'}), 400
        
        result = writer.expand_content(text)
        return jsonify({'success': True, **result}), 200
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@writing_bp.route('/vocabulary', methods=['POST'])
def vocabulary():
    """Get vocabulary improvement suggestions"""
    try:
        data = request.json
        text = data.get('text', '')
        
        if not text:
            return jsonify({'error': 'Text is required'}), 400
        
        result = writer.improve_vocabulary(text)
        return jsonify({'success': True, **result}), 200
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@writing_bp.route('/grammar-fix', methods=['POST'])
def grammar_fix():
    """Fix grammar automatically"""
    try:
        data = request.json
        text = data.get('text', '')
        
        if not text:
            return jsonify({'error': 'Text is required'}), 400
        
        result = writer.fix_grammar(text)
        return jsonify({'success': True, **result}), 200
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500
