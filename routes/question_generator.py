"""
API Routes for Question Generator
"""
from flask import Blueprint, request, jsonify
from ai_modules.question_generator import QuestionGenerator

question_bp = Blueprint('question', __name__, url_prefix='/api/question')

generator = QuestionGenerator()

@question_bp.route('/mcqs', methods=['POST'])
def generate_mcqs():
    """Generate MCQs"""
    try:
        data = request.json
        topic = data.get('topic', 'General Knowledge')
        num_questions = data.get('num_questions', 5)
        
        result = generator.generate_mcqs(topic, num_questions)
        return jsonify({'success': True, **result}), 200
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@question_bp.route('/viva', methods=['POST'])
def generate_viva():
    """Generate Viva questions"""
    try:
        data = request.json
        topic = data.get('topic', 'General Knowledge')
        num_questions = data.get('num_questions', 5)
        
        result = generator.generate_viva_questions(topic, num_questions)
        return jsonify({'success': True, **result}), 200
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@question_bp.route('/interview', methods=['POST'])
def generate_interview():
    """Generate Interview questions"""
    try:
        data = request.json
        topic = data.get('topic', 'General Knowledge')
        num_questions = data.get('num_questions', 5)
        
        result = generator.generate_interview_questions(topic, num_questions)
        return jsonify({'success': True, **result}), 200
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@question_bp.route('/short-answer', methods=['POST'])
def generate_short_answer():
    """Generate Short Answer questions"""
    try:
        data = request.json
        topic = data.get('topic', 'General Knowledge')
        num_questions = data.get('num_questions', 5)
        
        result = generator.generate_short_answer_questions(topic, num_questions)
        return jsonify({'success': True, **result}), 200
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@question_bp.route('/long-answer', methods=['POST'])
def generate_long_answer():
    """Generate Long Answer questions"""
    try:
        data = request.json
        topic = data.get('topic', 'General Knowledge')
        num_questions = data.get('num_questions', 3)
        
        result = generator.generate_long_answer_questions(topic, num_questions)
        return jsonify({'success': True, **result}), 200
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500
