"""
API Routes for Authentication and User Management
"""
from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from utils.auth import AuthManager, token_required
from database import Database
from bson import ObjectId

auth_bp = Blueprint('auth', __name__, url_prefix='/api/auth')

@auth_bp.route('/register', methods=['POST'])
def register():
    """Register new user"""
    try:
        data = request.json
        name = data.get('name', '').strip()
        email = data.get('email', '').strip().lower()
        password = data.get('password', '')
        
        if not name or not email or not password:
            return jsonify({'error': 'All fields are required'}), 400
        
        if len(password) < 6:
            return jsonify({'error': 'Password must be at least 6 characters'}), 400
        
        result = AuthManager.register_user(name, email, password)
        
        if result['success']:
            return jsonify(result), 201
        else:
            return jsonify(result), 400
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@auth_bp.route('/login', methods=['POST'])
def login():
    """Login user"""
    try:
        data = request.json
        email = data.get('email', '').strip().lower()
        password = data.get('password', '')
        
        if not email or not password:
            return jsonify({'error': 'Email and password are required'}), 400
        
        result = AuthManager.login_user(email, password)
        
        if result['success']:
            Database.log_analytics(str(result['user_id']), 'login')
            return jsonify(result), 200
        else:
            return jsonify(result), 401
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@auth_bp.route('/profile', methods=['GET'])
@token_required
def get_profile(user_id):
    """Get user profile"""
    try:
        user = Database.get_user_by_id(user_id)
        
        if not user:
            return jsonify({'error': 'User not found'}), 404
        
        return jsonify({
            'success': True,
            'user': {
                'id': str(user['_id']),
                'name': user['name'],
                'email': user['email'],
                'created_at': user.get('created_at', '').isoformat() if hasattr(user.get('created_at', ''), 'isoformat') else str(user.get('created_at', '')),
                'is_active': user.get('is_active', True)
            }
        })
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@auth_bp.route('/history', methods=['GET'])
@token_required
def get_history(user_id):
    """Get user's analysis history"""
    try:
        limit = request.args.get('limit', 20, type=int)
        history = Database.get_user_history(user_id, limit)
        
        # Convert ObjectId to string
        for item in history:
            item['_id'] = str(item['_id'])
            item['user_id'] = str(item['user_id'])
            if 'created_at' in item:
                item['created_at'] = item['created_at'].isoformat()
        
        return jsonify({
            'success': True,
            'count': len(history),
            'history': history
        })
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@auth_bp.route('/analytics', methods=['GET'])
@token_required
def get_analytics(user_id):
    """Get user analytics"""
    try:
        analytics = Database.get_analytics_summary(user_id)
        
        return jsonify({
            'success': True,
            'analytics': analytics
        })
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@auth_bp.route('/verify', methods=['GET'])
@jwt_required()
def verify_token():
    """Verify JWT token"""
    try:
        user_id = get_jwt_identity()
        return jsonify({
            'success': True,
            'user_id': user_id,
            'message': 'Token is valid'
        })
    except:
        return jsonify({'error': 'Invalid token'}), 401
