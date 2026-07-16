"""
API Routes for Email Generator
"""
from flask import Blueprint, request, jsonify
from ai_modules.email_generator import EmailGenerator

email_bp = Blueprint('email', __name__, url_prefix='/api/email')

generator = EmailGenerator()

@email_bp.route('/types', methods=['GET'])
def get_email_types():
    """Get available email types"""
    try:
        types = generator.get_email_types()
        return jsonify({'success': True, 'email_types': types}), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@email_bp.route('/generate', methods=['POST'])
def generate_email():
    """Generate email based on type"""
    try:
        data = request.json
        email_type = data.get('type', '')
        params = data.get('params', {})
        
        if email_type == 'leave_letter':
            result = generator.generate_leave_letter(
                params.get('recipient', ''),
                params.get('start_date', ''),
                params.get('end_date', ''),
                params.get('reason', ''),
                params.get('colleague', ''),
                params.get('sender_name', '')
            )
        elif email_type == 'complaint_letter':
            result = generator.generate_complaint_letter(
                params.get('recipient', ''),
                params.get('subject', ''),
                params.get('details', ''),
                params.get('impact', ''),
                params.get('sender_name', '')
            )
        elif email_type == 'business_email':
            result = generator.generate_business_email(
                params.get('recipient', ''),
                params.get('purpose', ''),
                params.get('details', ''),
                params.get('sender_name', '')
            )
        elif email_type == 'thank_you_email':
            result = generator.generate_thank_you_email(
                params.get('recipient', ''),
                params.get('reason', ''),
                params.get('quality', ''),
                params.get('personal_message', ''),
                params.get('opportunity', ''),
                params.get('sender_name', '')
            )
        elif email_type == 'job_application_email':
            result = generator.generate_job_application_email(
                params.get('position', ''),
                params.get('company', ''),
                params.get('years', ''),
                params.get('field', ''),
                params.get('skills', ''),
                params.get('sender_name', '')
            )
        else:
            return jsonify({'error': 'Invalid email type'}), 400
        
        return jsonify({'success': True, **result}), 200
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500
