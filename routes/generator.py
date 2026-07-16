"""
API Routes for AI Text Generation
"""
from flask import Blueprint, request, jsonify
from ai_modules.text_generator import TextGenerator
from database import Database

gen_bp = Blueprint('generator', __name__, url_prefix='/api/generate')

text_gen = TextGenerator(use_transformers=False)

@gen_bp.route('/text', methods=['POST'])
def generate_text():
    """Generate text using Markov chain or Transformer"""
    try:
        data = request.json
        
        training_text = data.get('text', '')
        start_word = data.get('start_word', '')
        method = data.get('method', 'markov')  # markov, transformer, hybrid
        length = data.get('length', 20)
        user_id = data.get('user_id')  # Optional for logging
        
        if not training_text or not start_word:
            return jsonify({'error': 'Missing required fields'}), 400
        
        # Generate based on method
        text_gen.build_markov_map(training_text)
        
        if method == 'markov':
            result = text_gen.generate_markov(start_word, length)
        elif method == 'transformer':
            result = text_gen.generate_transformer(start_word, length)
        else:  # hybrid
            result = text_gen.generate_hybrid(training_text, start_word, length // 2, length)
        
        # Log to database if user_id provided
        if user_id:
            Database.save_history(
                user_id,
                f"{start_word}...",
                result,
                'text_generation',
                {'method': method, 'length': length}
            )
        
        return jsonify({
            'success': True,
            'method': method,
            'input': start_word,
            'generated_text': result,
            'length': len(result.split())
        })
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@gen_bp.route('/autocomplete', methods=['POST'])
def autocomplete():
    """Get word suggestions for autocomplete"""
    try:
        data = request.json
        training_text = data.get('text', '')
        current_text = data.get('current_text', '')
        suggestions_count = data.get('suggestions', 5)
        
        text_gen.build_markov_map(training_text)
        suggestions = text_gen.autocomplete(current_text, suggestions_count)
        
        return jsonify({
            'success': True,
            'suggestions': suggestions,
            'count': len(suggestions)
        })
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@gen_bp.route('/story', methods=['POST'])
def generate_story():
    """Generate a short story"""
    try:
        data = request.json
        theme = data.get('theme', 'adventure')
        length = data.get('length', 50)  # sentences
        
        # Simple story generation
        story_starters = {
            'adventure': 'Once upon a time, in a distant land, there lived a brave adventurer.',
            'romance': 'Two souls met under the starlit sky, and their hearts began to dance.',
            'mystery': 'In a dark mansion, a secret lay hidden behind closed doors.',
            'fantasy': 'In a magical realm where dragons fly, an epic quest begins.'
        }
        
        starter = story_starters.get(theme, story_starters['adventure'])
        story = starter
        
        return jsonify({
            'success': True,
            'theme': theme,
            'story': story,
            'length': len(story.split())
        })
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500
