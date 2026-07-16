"""
Database module for MongoDB integration
"""
from pymongo import MongoClient
from datetime import datetime
from config import config
import os

# MongoDB Client
client = MongoClient(config.MONGO_URI)
db = client.wordflow_db

class Database:
    """Database helper class"""
    
    @staticmethod
    def init_db():
        """Initialize database collections"""
        # Create collections if they don't exist
        if 'users' not in db.list_collection_names():
            db.create_collection('users')
            db.users.create_index('email', unique=True)
        
        if 'history' not in db.list_collection_names():
            db.create_collection('history')
        
        if 'analytics' not in db.list_collection_names():
            db.create_collection('analytics')
        
        # New collections for enhanced features
        if 'writing_history' not in db.list_collection_names():
            db.create_collection('writing_history')
        
        if 'document_analysis' not in db.list_collection_names():
            db.create_collection('document_analysis')
        
        if 'resume_analysis' not in db.list_collection_names():
            db.create_collection('resume_analysis')
        
        if 'email_history' not in db.list_collection_names():
            db.create_collection('email_history')
        
        if 'speech_history' not in db.list_collection_names():
            db.create_collection('speech_history')
        
        if 'question_history' not in db.list_collection_names():
            db.create_collection('question_history')
        
        if 'tone_history' not in db.list_collection_names():
            db.create_collection('tone_history')
        
        if 'user_settings' not in db.list_collection_names():
            db.create_collection('user_settings')
    
    # --- User Operations ---
    @staticmethod
    def create_user(name, email, password_hash):
        """Create a new user"""
        user_data = {
            'name': name,
            'email': email,
            'password': password_hash,
            'created_at': datetime.utcnow(),
            'is_admin': False,
            'is_active': True
        }
        result = db.users.insert_one(user_data)
        return result.inserted_id
    
    @staticmethod
    def get_user_by_email(email):
        """Get user by email"""
        return db.users.find_one({'email': email})
    
    @staticmethod
    def get_user_by_id(user_id):
        """Get user by ID"""
        from bson import ObjectId
        return db.users.find_one({'_id': ObjectId(user_id)})
    
    # --- History Operations ---
    @staticmethod
    def save_history(user_id, input_text, generated_text, module_type, metadata=None):
        """Save text generation history"""
        history_data = {
            'user_id': user_id,
            'input': input_text,
            'generated': generated_text,
            'module_type': module_type,  # 'text_gen', 'sentiment', 'grammar', etc.
            'metadata': metadata or {},
            'created_at': datetime.utcnow()
        }
        result = db.history.insert_one(history_data)
        return result.inserted_id
    
    @staticmethod
    def get_user_history(user_id, limit=20):
        """Get user's history"""
        from bson import ObjectId
        return list(db.history.find({'user_id': ObjectId(user_id)})
                    .sort('created_at', -1)
                    .limit(limit))
    
    # --- Analytics Operations ---
    @staticmethod
    def log_analytics(user_id, action, details=None):
        """Log user analytics"""
        analytics_data = {
            'user_id': user_id,
            'action': action,
            'details': details or {},
            'timestamp': datetime.utcnow()
        }
        db.analytics.insert_one(analytics_data)
    
    @staticmethod
    def get_analytics_summary(user_id):
        """Get user analytics summary"""
        from bson import ObjectId
        pipeline = [
            {'$match': {'user_id': ObjectId(user_id)}},
            {'$group': {
                '_id': '$action',
                'count': {'$sum': 1},
                'last_action': {'$max': '$timestamp'}
            }},
            {'$sort': {'count': -1}}
        ]
        return list(db.analytics.aggregate(pipeline))
    
    # --- User Settings Operations ---
    @staticmethod
    def save_user_settings(user_id, settings):
        """Save user settings (theme, preferences, etc.)"""
        from bson import ObjectId
        
        result = db.user_settings.update_one(
            {'user_id': ObjectId(user_id)},
            {
                '$set': {
                    'user_id': ObjectId(user_id),
                    'settings': settings,
                    'updated_at': datetime.utcnow()
                }
            },
            upsert=True
        )
        return result.upserted_id or result.modified_count
    
    @staticmethod
    def get_user_settings(user_id):
        """Get user settings"""
        from bson import ObjectId
        settings = db.user_settings.find_one({'user_id': ObjectId(user_id)})
        return settings.get('settings', {}) if settings else {'theme': 'light', 'language': 'en'}
    
    # --- General History Save ---
    @staticmethod
    def save_feature_history(user_id, feature_type, input_data, output_data, metadata=None):
        """Save history for any feature"""
        history_data = {
            'user_id': user_id,
            'feature_type': feature_type,  # 'writing', 'email', 'speech', etc.
            'input': input_data,
            'output': output_data,
            'metadata': metadata or {},
            'created_at': datetime.utcnow()
        }
        
        result = db.history.insert_one(history_data)
        return result.inserted_id
    
    @staticmethod
    def get_feature_history(user_id, feature_type, limit=20):
        """Get history for specific feature"""
        from bson import ObjectId
        return list(db.history.find({
            'user_id': ObjectId(user_id),
            'feature_type': feature_type
        })
        .sort('created_at', -1)
        .limit(limit))

# Initialize database
Database.init_db()
