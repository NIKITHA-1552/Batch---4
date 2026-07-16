"""
API Routes for Translation and Export
"""
from flask import Blueprint, request, jsonify, send_file
from ai_modules.translator import translate_text
from utils.export import ExportManager
from database import Database
import os

support_bp = Blueprint('support', __name__, url_prefix='/api')

# --- TRANSLATION ROUTES ---
translation_bp = Blueprint('translation', __name__, url_prefix='/api/translate')

@translation_bp.route('/text', methods=['POST'])
def translate_route():
    """Translate text to target language"""
    try:
        data = request.json
        text = data.get('text', '')
        target_lang = data.get('target_language', 'en')
        user_id = data.get('user_id')
        
        if not text:
            return jsonify({'error': 'Text is required'}), 400
        
        translated = translate_text(text, target_lang)
        
        if user_id:
            Database.save_history(
                user_id,
                text[:100],
                translated,
                'translation',
                {'target_language': target_lang}
            )
        
        return jsonify({
            'success': True,
            'translated_text': translated
        })
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@translation_bp.route('/detect', methods=['POST'])
def detect_language():
    """Detect language of text"""
    try:
        # Simple stub - language detection would require additional libraries
        return jsonify({
            'success': True,
            'detected_language': 'unknown',
            'message': 'Language detection requires additional setup'
        })
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@translation_bp.route('/multiple', methods=['POST'])
def translate_multiple():
    """Translate to multiple languages"""
    try:
        data = request.json
        text = data.get('text', '')
        target_languages = data.get('target_languages', ['es', 'fr', 'de'])
        user_id = data.get('user_id')
        
        if not text:
            return jsonify({'error': 'Text is required'}), 400
        
        translations = {}
        for lang in target_languages:
            try:
                translated = translate_text(text, lang)
                translations[lang] = translated
            except:
                translations[lang] = 'Translation failed'
        
        if user_id:
            Database.save_history(
                user_id,
                text[:100],
                'Multiple translations created',
                'multi_translation',
                {'languages': len(translations)}
            )
        
        return jsonify({
            'success': True,
            'translations': translations,
            'count': len(translations)
        })
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@translation_bp.route('/languages', methods=['GET'])
def get_supported_languages():
    """Get list of supported languages"""
    try:
        languages = {
            'ta': 'Tamil',
            'te': 'Telugu',
            'ml': 'Malayalam',
            'hi': 'Hindi',
            'fr': 'French',
            'de': 'German',
            'es': 'Spanish',
            'pt': 'Portuguese',
            'ru': 'Russian',
            'ja': 'Japanese',
            'zh-cn': 'Chinese (Simplified)',
            'ar': 'Arabic'
        }
        return jsonify({
            'success': True,
            'languages': languages,
            'count': len(languages)
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500

# --- EXPORT ROUTES ---
export_bp = Blueprint('export', __name__, url_prefix='/api/export')

@export_bp.route('/pdf', methods=['POST'])
def export_pdf():
    """Export content as PDF"""
    try:
        data = request.json
        content = data.get('content', '')
        title = data.get('title', 'WordFlow AI Generated Content')
        filename = data.get('filename', 'export.pdf')
        user_id = data.get('user_id')
        
        if not content:
            return jsonify({'error': 'Content is required'}), 400
        
        result = ExportManager.export_to_pdf(content, filename, title)
        
        if result['success'] and user_id:
            Database.log_analytics(user_id, 'export_pdf')
        
        return jsonify(result)
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@export_bp.route('/docx', methods=['POST'])
def export_docx():
    """Export content as DOCX"""
    try:
        data = request.json
        content = data.get('content', '')
        title = data.get('title', 'WordFlow AI Generated Content')
        filename = data.get('filename', 'export.docx')
        user_id = data.get('user_id')
        
        if not content:
            return jsonify({'error': 'Content is required'}), 400
        
        result = ExportManager.export_to_docx(content, filename, title)
        
        if result['success'] and user_id:
            Database.log_analytics(user_id, 'export_docx')
        
        return jsonify(result)
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@export_bp.route('/txt', methods=['POST'])
def export_txt():
    """Export content as TXT"""
    try:
        data = request.json
        content = data.get('content', '')
        filename = data.get('filename', 'export.txt')
        user_id = data.get('user_id')
        
        if not content:
            return jsonify({'error': 'Content is required'}), 400
        
        result = ExportManager.export_to_txt(content, filename)
        
        if result['success'] and user_id:
            Database.log_analytics(user_id, 'export_txt')
        
        return jsonify(result)
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@export_bp.route('/report', methods=['POST'])
def export_report():
    """Export comprehensive analysis report"""
    try:
        data = request.json
        analysis_data = data.get('analysis', {})
        filename = data.get('filename', 'analysis_report.docx')
        user_id = data.get('user_id')
        
        if not analysis_data:
            return jsonify({'error': 'Analysis data is required'}), 400
        
        result = ExportManager.export_analysis_report(analysis_data, filename)
        
        if result['success'] and user_id:
            Database.log_analytics(user_id, 'export_report')
        
        return jsonify(result)
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@export_bp.route('/download/<filename>', methods=['GET'])
def download_file(filename):
    """Download exported file"""
    try:
        filepath = os.path.join('exports', filename)
        
        if not os.path.exists(filepath):
            return jsonify({'error': 'File not found'}), 404
        
        return send_file(filepath, as_attachment=True)
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500
