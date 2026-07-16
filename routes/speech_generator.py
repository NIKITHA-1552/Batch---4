"""
API Routes for Speech and Presentation Generator
"""
from flask import Blueprint, request, jsonify
from ai_modules.speech_generator import SpeechGenerator

speech_bp = Blueprint('speech', __name__, url_prefix='/api/speech')

generator = SpeechGenerator()

@speech_bp.route('/1-minute', methods=['POST'])
def generate_1_minute():
    """Generate 1-minute speech"""
    try:
        data = request.json
        topic = data.get('topic', 'technology')
        
        result = generator.generate_1_minute_speech(topic)
        return jsonify({'success': True, **result}), 200
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@speech_bp.route('/3-minute', methods=['POST'])
def generate_3_minute():
    """Generate 3-minute speech"""
    try:
        data = request.json
        topic = data.get('topic', 'technology')
        
        result = generator.generate_3_minute_speech(topic)
        return jsonify({'success': True, **result}), 200
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@speech_bp.route('/seminar', methods=['POST'])
def generate_seminar():
    """Generate seminar content"""
    try:
        data = request.json
        topic = data.get('topic', 'technology')
        audience = data.get('audience', 'general audience')
        
        result = generator.generate_seminar_content(topic, audience)
        return jsonify({'success': True, **result}), 200
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@speech_bp.route('/presentation', methods=['POST'])
def generate_presentation():
    """Generate presentation script"""
    try:
        data = request.json
        title = data.get('title', 'Presentation')
        topics = data.get('topics', ['Introduction', 'Main Points', 'Conclusion'])
        num_slides = data.get('num_slides', 10)
        
        result = generator.generate_presentation_script(title, topics, num_slides)
        return jsonify({'success': True, **result}), 200
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@speech_bp.route('/college-presentation', methods=['POST'])
def generate_college_presentation():
    """Generate college presentation"""
    try:
        data = request.json
        subject = data.get('subject', 'General Studies')
        topic = data.get('topic', 'General Topic')
        num_slides = data.get('num_slides', 8)
        
        result = generator.generate_college_presentation(subject, topic, num_slides)
        return jsonify({'success': True, **result}), 200
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500
