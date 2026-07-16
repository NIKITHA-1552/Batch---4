"""
API Routes for Resume Analyzer
"""
from flask import Blueprint, request, jsonify
from ai_modules.resume_analyzer import ResumeAnalyzer
from database import Database
import os

resume_bp = Blueprint('resume', __name__, url_prefix='/api/resume')

resume_analyzer = ResumeAnalyzer()

@resume_bp.route('/upload', methods=['POST'])
def upload_resume():
    """Upload and analyze resume"""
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
        
        # For now, read as text (supports .txt)
        # For PDF/DOCX, would need additional processing
        if file_ext == 'txt':
            with open(file_path, 'r', encoding='utf-8') as f:
                resume_text = f.read()
        else:
            return jsonify({'error': f'File type .{file_ext} not yet supported. Use .txt files.'}), 400
        
        # Generate analysis report
        report = resume_analyzer.generate_resume_report(resume_text)
        
        return jsonify({'success': True, 'report': report}), 200
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@resume_bp.route('/analyze', methods=['POST'])
def analyze_resume():
    """Analyze resume text directly"""
    try:
        data = request.json
        resume_text = data.get('text', '')
        
        if not resume_text:
            return jsonify({'error': 'Resume text is required'}), 400
        
        report = resume_analyzer.generate_resume_report(resume_text)
        
        return jsonify({'success': True, 'report': report}), 200
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@resume_bp.route('/ats-score', methods=['POST'])
def get_ats_score():
    """Get ATS compatibility score"""
    try:
        data = request.json
        resume_text = data.get('text', '')
        
        if not resume_text:
            return jsonify({'error': 'Resume text is required'}), 400
        
        ats_score = resume_analyzer.calculate_ats_score(resume_text)
        
        return jsonify({'success': True, **ats_score}), 200
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@resume_bp.route('/skills', methods=['POST'])
def analyze_skills():
    """Analyze skills in resume"""
    try:
        data = request.json
        resume_text = data.get('text', '')
        
        if not resume_text:
            return jsonify({'error': 'Resume text is required'}), 400
        
        skills = resume_analyzer.analyze_skills(resume_text)
        
        return jsonify({'success': True, **skills}), 200
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500
