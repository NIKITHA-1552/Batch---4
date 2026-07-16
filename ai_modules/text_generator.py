"""
Advanced AI Text Generation Module
Hybrid approach using Markov Chain + Transformers (optional)
"""
import random
import re
from collections import defaultdict

try:
    from transformers import pipeline, AutoTokenizer, AutoModelForCausalLM
    HAS_TRANSFORMERS = True
except ImportError:
    HAS_TRANSFORMERS = False

class TextGenerator:
    """Text generation using hybrid Markov + Transformers approach"""
    
    def __init__(self, use_transformers=False):
        self.word_map = {}
        self.use_transformers = use_transformers and HAS_TRANSFORMERS
        
        if self.use_transformers:
            try:
                self.model_name = "distilgpt2"
                self.tokenizer = AutoTokenizer.from_pretrained(self.model_name)
                self.model = AutoModelForCausalLM.from_pretrained(self.model_name)
                self.generator = pipeline('text-generation', 
                                         model=self.model,
                                         tokenizer=self.tokenizer,
                                         device=-1)  # Use CPU
            except Exception as e:
                print(f"Warning: Transformer model not available: {e}")
                self.use_transformers = False
    
    # --- Markov Chain Methods ---
    def build_markov_map(self, text):
        """Build word transition map from text"""
        words = re.findall(r'\b\w+\b', text.lower())
        self.word_map = defaultdict(list)
        
        for i in range(len(words) - 1):
            self.word_map[words[i]].append(words[i + 1])
        
        return self.word_map
    
    def generate_markov(self, start_word, length=20):
        """Generate text using Markov Chain"""
        if start_word.lower() not in self.word_map:
            return f"Start word '{start_word}' not found in training text."
        
        result = [start_word.lower()]
        current = start_word.lower()
        
        for _ in range(length - 1):
            next_words = self.word_map.get(current, [])
            if not next_words:
                break
            next_word = random.choice(next_words)
            result.append(next_word)
            current = next_word
        
        return " ".join(result)
    
    # --- Transformer Methods ---
    def generate_transformer(self, prompt, max_length=100, num_return_sequences=1):
        """Generate text using Transformer model"""
        if not self.use_transformers:
            return "Transformer model not available. Use Markov chain method."
        
        try:
            outputs = self.generator(
                prompt,
                max_length=max_length,
                num_return_sequences=num_return_sequences,
                do_sample=True,
                top_p=0.95,
                top_k=50,
                temperature=0.7,
                pad_token_id=50256
            )
            return outputs[0]['generated_text']
        except Exception as e:
            return f"Error generating text: {str(e)}"
    
    # --- Hybrid Method ---
    def generate_hybrid(self, training_text, prompt, markov_length=15, 
                       transformer_length=80):
        """Combine Markov Chain and Transformer for better results"""
        # Build Markov map from training text
        self.build_markov_map(training_text)
        
        # Generate using Markov for consistency with training data
        words = prompt.split()
        if words[0].lower() in self.word_map:
            markov_part = self.generate_markov(words[0], markov_length)
        else:
            markov_part = prompt
        
        # Use transformer for creative continuation
        if self.use_transformers:
            continuation = self.generate_transformer(markov_part, transformer_length)
            return continuation
        else:
            return markov_part
    
    # --- Auto-Complete Method ---
    def autocomplete(self, text, suggestions=5):
        """Suggest next words based on current text"""
        words = re.findall(r'\b\w+\b', text.lower())
        if not words:
            return []
        
        last_word = words[-1]
        next_words = self.word_map.get(last_word, [])
        
        if not next_words:
            return []
        
        # Get unique suggestions
        unique_words = list(set(next_words))
        return sorted(unique_words)[:suggestions]

# Initialize generator
text_generator = TextGenerator(use_transformers=False)  # Set True if CUDA available
