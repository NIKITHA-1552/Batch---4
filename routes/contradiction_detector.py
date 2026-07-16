"""
API Routes for Contradiction Detector
"""
from flask import Blueprint, request, jsonify
from ai_modules.contradiction_detector import ContradictionDetector

contradiction_bp = Blueprint('contradiction', __name__, url_prefix='/api/contradiction')

detector = ContradictionDetector()

@contradiction_bp.route('/detect', methods=['POST'])
def detect_contradictions():
    """Detect contradictions between two texts"""
    try:
        data = request.json
        text1 = data.get('text1', '')
        text2 = data.get('text2', '')
        
        if not text1 or not text2:
            return jsonify({'error': 'Both texts are required'}), 400
        
        result = detector.detect_contradictions(text1, text2)
        return jsonify({'success': True, **result}), 200
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@contradiction_bp.route('/conflicts', methods=['POST'])
def detect_conflicts():
    """Detect conflicting statements"""
    try:
        data = request.json
        text1 = data.get('text1', '')
        text2 = data.get('text2', '')
        
        if not text1 or not text2:
            return jsonify({'error': 'Both texts are required'}), 400
        
        result = detector.detect_conflicting_statements(text1, text2)
        return jsonify({'success': True, **result}), 200
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@contradiction_bp.route('/similarities', methods=['POST'])
def detect_similarities():
    """Detect similar statements"""
    try:
        data = request.json
        text1 = data.get('text1', '')
        text2 = data.get('text2', '')
        
        if not text1 or not text2:
            return jsonify({'error': 'Both texts are required'}), 400
        
        result = detector.detect_similar_statements(text1, text2)
        return jsonify({'success': True, **result}), 200
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@contradiction_bp.route('/report', methods=['POST'])
def generate_report():
    """Generate detailed analysis report"""
    try:
        data = request.json
        text1 = data.get('text1', '')
        text2 = data.get('text2', '')
        
        if not text1 or not text2:
            return jsonify({'error': 'Both texts are required'}), 400
        
        result = detector.generate_detailed_report(text1, text2)
        return jsonify({'success': True, **result}), 200
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500
