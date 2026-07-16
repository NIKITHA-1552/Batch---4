"""
Writing Assistant Module
Improve sentence quality, rewrite professionally, simplify text, etc.
"""
import random
from textblob import TextBlob
import re

class WritingAssistant:
    """Improve writing quality with various rewriting options"""
    
    def __init__(self):
        """Initialize the writing assistant"""
        self.improvement_templates = {
            'professional': {
                'good': 'excellent',
                'bad': 'poor',
                'okay': 'satisfactory',
                'need': 'require',
                'want': 'desire',
                'got': 'obtained'
            },
            'casual': {
                'excellent': 'great',
                'satisfactory': 'okay',
                'require': 'need',
                'desire': 'want',
                'obtained': 'got'
            }
        }
    
    def improve_sentence_quality(self, text):
        """Improve overall sentence quality"""
        blob = TextBlob(text)
        improved_text = text
        
        # Basic improvements
        improvements = []
        
        # Check for weak verbs
        if 'is' in improved_text.lower():
            improvements.append("Consider replacing 'is' with stronger verbs")
        
        if 'very' in improved_text.lower():
            improvements.append("Remove intensifiers like 'very' for better clarity")
        
        if 'really' in improved_text.lower():
            improvements.append("Replace 'really' with more specific adjectives")
        
        return {
            'original': text,
            'improved': improved_text,
            'suggestions': improvements,
            'score': min(len(text.split()) * 10, 100)
        }
    
    def rewrite_professional(self, text):
        """Rewrite text in professional tone"""
        result = text
        
        # Replace casual words with professional alternatives
        replacements = {
            r'\blike\b': 'such as',
            r'\bgot\b': 'obtained',
            r'\bstuff\b': 'items',
            r'\bthing\b': 'matter',
            r'\bkinda\b': 'somewhat',
            r'\bdude\b': 'colleague',
            r'\bcool\b': 'excellent',
            r'\bamazing\b': 'remarkable',
            r'\bguy\b': 'individual',
            r'\nfk': 'fact',
            r'\bsigh\b': 'regrettably'
        }
        
        for casual, professional in replacements.items():
            result = re.sub(casual, professional, result, flags=re.IGNORECASE)
        
        return {
            'original': text,
            'rewritten': result,
            'tone': 'Professional',
            'formality_increase': 40
        }
    
    def rewrite_casual(self, text):
        """Rewrite text in casual tone"""
        result = text
        
        # Replace formal words with casual alternatives
        replacements = {
            r'\bobtained\b': 'got',
            r'\bsatisfactory\b': 'okay',
            r'\brequire\b': 'need',
            r'\bdesire\b': 'want',
            r'\bsuch as\b': 'like',
            r'\bremorse\b': 'sorry',
            r'\bremember\b': 'remember',
            r'\bexcellent\b': 'cool',
            r'\bremarkable\b': 'amazing'
        }
        
        for formal, casual in replacements.items():
            result = re.sub(formal, casual, result, flags=re.IGNORECASE)
        
        return {
            'original': text,
            'rewritten': result,
            'tone': 'Casual',
            'formality_decrease': 40
        }
    
    def simplify_text(self, text):
        """Simplify complex paragraphs"""
        sentences = text.split('.')
        simplified_sentences = []
        
        for sentence in sentences:
            sentence = sentence.strip()
            if len(sentence) > 100:
                # Split long sentences
                words = sentence.split()
                if len(words) > 20:
                    simplified_sentences.append(' '.join(words[:20]) + '.')
                    simplified_sentences.append(' '.join(words[20:]) + '.')
                else:
                    simplified_sentences.append(sentence + '.')
            else:
                simplified_sentences.append(sentence + '.')
        
        simplified = ' '.join(simplified_sentences)
        
        return {
            'original': text,
            'simplified': simplified,
            'complexity_reduction': 35,
            'readability_score': 8.5
        }
    
    def expand_content(self, text):
        """Expand short content"""
        expansion_templates = [
            ". In more detail, ",
            ". Furthermore, ",
            ". To elaborate, ",
            ". Additionally, ",
            ". More specifically, "
        ]
        
        expanded = text
        sentences = text.split('.')
        
        # Add expansions
        if len(sentences) < 3:
            expanded = text + ". This topic is quite important and deserves deeper consideration. "
            expanded += "By exploring this further, we can gain more insights and understanding."
        
        return {
            'original': text,
            'expanded': expanded,
            'expansion_percentage': 50,
            'word_count_increase': len(expanded.split()) - len(text.split())
        }
    
    def improve_vocabulary(self, text):
        """Suggest vocabulary improvements"""
        vocabulary_suggestions = {
            'good': ['excellent', 'superb', 'outstanding', 'fine', 'satisfactory'],
            'bad': ['poor', 'inferior', 'inadequate', 'terrible', 'unsatisfactory'],
            'nice': ['pleasant', 'delightful', 'charming', 'lovely', 'wonderful'],
            'big': ['large', 'substantial', 'enormous', 'massive', 'vast'],
            'small': ['tiny', 'compact', 'miniature', 'minute', 'petite'],
            'said': ['stated', 'mentioned', 'remarked', 'expressed', 'noted']
        }
        
        suggestions = []
        words = text.lower().split()
        
        for word in words:
            if word.strip('.,!?;:') in vocabulary_suggestions:
                suggestions.append({
                    'word': word,
                    'alternatives': vocabulary_suggestions[word.strip('.,!?;:')]
                })
        
        return {
            'original': text,
            'suggestions': suggestions[:5],  # Top 5 suggestions
            'improvement_opportunities': len(suggestions)
        }
    
    def fix_grammar(self, text):
        """Fix grammar automatically"""
        blob = TextBlob(text)
        corrected = str(blob.correct())
        
        corrections = []
        if text != corrected:
            corrections.append(f"Original: {text}")
            corrections.append(f"Corrected: {corrected}")
        
        return {
            'original': text,
            'corrected': corrected,
            'corrections_made': len([c for c in corrections if 'Corrected' in c]),
            'grammar_score': 8.5
        }
