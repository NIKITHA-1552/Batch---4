"""
API Routes for Tone Detector and Converter
"""
from flask import Blueprint, request, jsonify
from ai_modules.tone_detector import ToneDetector

tone_bp = Blueprint('tone', __name__, url_prefix='/api/tone')

detector = ToneDetector()

@tone_bp.route('/detect', methods=['POST'])
def detect_tone():
    """Detect tone of text"""
    try:
        data = request.json
        text = data.get('text', '')
        
        if not text:
            return jsonify({'error': 'Text is required'}), 400
        
        result = detector.detect_tone(text)
        return jsonify({'success': True, **result}), 200
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@tone_bp.route('/convert', methods=['POST'])
def convert_tone():
    """Convert text tone"""
    try:
        data = request.json
        text = data.get('text', '')
        target_tone = data.get('target_tone', 'formal')
        
        if not text:
            return jsonify({'error': 'Text is required'}), 400
        
        result = detector.convert_tone(text, target_tone)
        return jsonify({'success': True, **result}), 200
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@tone_bp.route('/available-tones', methods=['GET'])
def get_available_tones():
    """Get list of available tones"""
    try:
        tones = ['formal', 'informal', 'friendly', 'professional', 'academic', 'polite']
        return jsonify({'success': True, 'available_tones': tones}), 200
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500
