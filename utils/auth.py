"""
Authentication utilities
"""
import bcrypt
from functools import wraps
from flask import request, jsonify
from flask_jwt_extended import create_access_token, jwt_required, get_jwt_identity
from database import Database

class AuthManager:
    """Manage authentication and authorization"""
    
    @staticmethod
    def hash_password(password):
        """Hash password with bcrypt"""
        salt = bcrypt.gensalt()
        return bcrypt.hashpw(password.encode('utf-8'), salt).decode('utf-8')
    
    @staticmethod
    def verify_password(password, password_hash):
        """Verify password against hash"""
        return bcrypt.checkpw(password.encode('utf-8'), password_hash.encode('utf-8'))
    
    @staticmethod
    def create_token(user_id, email):
        """Create JWT token"""
        access_token = create_access_token(identity=str(user_id))
        return access_token
    
    @staticmethod
    def register_user(name, email, password):
        """Register new user"""
        # Check if user exists
        existing_user = Database.get_user_by_email(email)
        if existing_user:
            return {'error': 'User already exists', 'success': False}
        
        # Hash password
        password_hash = AuthManager.hash_password(password)
        
        # Create user
        user_id = Database.create_user(name, email, password_hash)
        
        # Create token
        token = AuthManager.create_token(user_id, email)
        
        return {
            'user_id': str(user_id),
            'email': email,
            'token': token,
            'success': True
        }
    
    @staticmethod
    def login_user(email, password):
        """Login user"""
        user = Database.get_user_by_email(email)
        
        if not user:
            return {'error': 'User not found', 'success': False}
        
        if not AuthManager.verify_password(password, user['password']):
            return {'error': 'Invalid password', 'success': False}
        
        # Create token
        token = AuthManager.create_token(user['_id'], email)
        
        return {
            'user_id': str(user['_id']),
            'email': email,
            'name': user['name'],
            'token': token,
            'success': True
        }

def token_required(f):
    """Decorator for routes that require authentication"""
    @wraps(f)
    @jwt_required()
    def decorated(*args, **kwargs):
        current_user_id = get_jwt_identity()
        return f(current_user_id, *args, **kwargs)
    return decorated
