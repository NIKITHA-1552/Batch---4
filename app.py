"""
WordFlow AI - Advanced LLM-Based Intelligent Text Generation System
Main Application File
"""
from flask import Flask, render_template, jsonify
from flask_cors import CORS
from flask_jwt_extended import JWTManager
from config import config
from database import Database
import os

# Import Blueprints
from routes.generator import gen_bp
from routes.analysis import analysis_bp
from routes.auth import auth_bp
from routes.translation_export import translation_bp, export_bp, support_bp
from routes.writing_assistant import writing_bp
from routes.document_analyzer import analyzer_bp
from routes.resume_analyzer import resume_bp
from routes.email_generator import email_bp
from routes.speech_generator import speech_bp
from routes.question_generator import question_bp
from routes.tone_detector import tone_bp
from routes.contradiction_detector import contradiction_bp

# Initialize Flask App
app = Flask(__name__)
app.config.from_object(config)

# Initialize extensions
CORS(app)
jwt = JWTManager(app)

# Initialize database
Database.init_db()

# Register Blueprints
app.register_blueprint(gen_bp)
app.register_blueprint(analysis_bp)
app.register_blueprint(auth_bp)
app.register_blueprint(translation_bp)
app.register_blueprint(export_bp)
app.register_blueprint(support_bp)
app.register_blueprint(writing_bp)
app.register_blueprint(analyzer_bp)
app.register_blueprint(resume_bp)
app.register_blueprint(email_bp)
app.register_blueprint(speech_bp)
app.register_blueprint(question_bp)
app.register_blueprint(tone_bp)
app.register_blueprint(contradiction_bp)

# Ensure necessary directories exist
os.makedirs('uploads', exist_ok=True)
os.makedirs('exports', exist_ok=True)

# --- Frontend Routes ---
@app.route("/")
def home():
    """Render home page"""
    return render_template("index.html")

@app.route("/dashboard")
def dashboard():
    """Render dashboard"""
    return render_template("index.html")

@app.route("/login")
def login_page():
    """Render login page"""
    return render_template("login.html")

@app.route("/signup")
def signup_page():
    """Render signup page"""
    return render_template("signup.html")

# --- Backward Compatibility Route ---
@app.route("/analyze", methods=["POST"])
def analyze_legacy():
    """Legacy endpoint for backward compatibility"""
    from flask import request
    from ai_modules.text_generator import TextGenerator
    
    data = request.json
    text = data.get("text", "")
    start = data.get("start", "")
    
    gen = TextGenerator(use_transformers=False)
    gen.build_markov_map(text)
    generated = gen.generate_markov(start, 20)
    
    return jsonify({
        "generated": generated
    })

# --- Health Check ---
@app.route("/api/health", methods=["GET"])
def health_check():
    """API health check"""
    return jsonify({
        'status': 'healthy',
        'service': 'WordFlow AI',
        'version': '2.0.0',
        'features': [
            'text_generation',
            'sentiment_analysis',
            'grammar_check',
            'keyword_extraction',
            'text_summarization',
            'language_translation',
            'export_to_pdf',
            'export_to_docx',
            'user_authentication',
            'history_tracking'
        ]
    }), 200

@app.route("/api/docs", methods=["GET"])
def api_docs():
    """API documentation"""
    return jsonify({
        'endpoints': {
            'text_generation': '/api/generate/text',
            'sentiment_analysis': '/api/analyze/sentiment',
            'grammar_check': '/api/analyze/grammar',
            'keyword_extraction': '/api/analyze/keywords',
            'text_summarization': '/api/analyze/summarize',
            'comprehensive_analysis': '/api/analyze/comprehensive',
            'translation': '/api/translate/text',
            'export': '/api/export/*',
            'authentication': '/api/auth/*'
        },
        'documentation': 'Visit /api/docs for more information'
    }), 200

# --- Translation Route ---
@app.route("/translate", methods=["POST"])
def translate():
    """Direct translation endpoint"""
    from flask import request
    from ai_modules.translator import translate_text

    data = request.get_json() or {}
    text = data.get('text')
    target_language = data.get('target_language') or data.get('language')

    if not text:
        return jsonify({
            "success": False,
            "error": "No text provided"
        }), 400

    if not target_language:
        return jsonify({
            "success": False,
            "error": "Target language is required"
        }), 400

    try:
        translated = translate_text(text, target_language)
        return jsonify({
            "success": True,
            "translated_text": translated
        })
    except Exception as e:
        return jsonify({
            "success": False,
            "error": str(e)
        }), 500

# --- Error Handlers ---
@app.errorhandler(404)
def not_found(error):
    """Handle 404 errors"""
    return jsonify({'error': 'Resource not found'}), 404

@app.errorhandler(500)
def server_error(error):
    """Handle 500 errors"""
    return jsonify({'error': 'Internal server error'}), 500

@app.errorhandler(401)
def unauthorized(error):
    """Handle authorization errors"""
    return jsonify({'error': 'Unauthorized access'}), 401

# --- Application Entry Point ---
if __name__ == "__main__":
    # Development server
    app.run(
        host="0.0.0.0",
        port=5001,
        debug=config.DEBUG,
        use_reloader=True
    )