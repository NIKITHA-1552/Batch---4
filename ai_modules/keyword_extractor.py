"""
Keyword Extraction Module
Extract important keywords and phrases from text
"""
from collections import Counter
import re
import nltk
from nltk.corpus import stopwords

# Download required NLTK data
try:
    nltk.data.find('corpora/stopwords')
except LookupError:
    nltk.download('stopwords')

class KeywordExtractor:
    """Extract keywords from text"""
    
    def __init__(self):
        self.stop_words = set(stopwords.words('english'))
    
    def extract_simple(self, text, num_keywords=10):
        """Simple keyword extraction based on word frequency"""
        # Clean and tokenize
        words = re.findall(r'\b\w+\b', text.lower())
        
        # Remove stopwords
        filtered_words = [w for w in words if w not in self.stop_words and len(w) > 3]
        
        # Get most common
        word_freq = Counter(filtered_words)
        top_keywords = word_freq.most_common(num_keywords)
        
        return {
            'method': 'frequency',
            'keywords': [word for word, freq in top_keywords],
            'frequencies': {word: freq for word, freq in top_keywords}
        }
    
    def extract_with_scores(self, text, num_keywords=10):
        """Extract keywords with TF-IDF like scoring"""
        words = re.findall(r'\b\w+\b', text.lower())
        filtered_words = [w for w in words if w not in self.stop_words and len(w) > 3]
        
        total_words = len(filtered_words)
        if total_words == 0:
            return {'keywords': [], 'scores': {}}
        
        word_freq = Counter(filtered_words)
        
        # Calculate scores
        scores = {}
        for word, count in word_freq.items():
            tf = count / total_words
            scores[word] = round(tf * 100, 2)
        
        sorted_keywords = sorted(scores.items(), key=lambda x: x[1], reverse=True)
        
        return {
            'method': 'tf_scoring',
            'keywords': [word for word, score in sorted_keywords[:num_keywords]],
            'scores': dict(sorted_keywords[:num_keywords])
        }
    
    def extract_phrases(self, text, phrase_length=2, num_phrases=10):
        """Extract keyword phrases (bigrams, trigrams)"""
        words = re.findall(r'\b\w+\b', text.lower())
        filtered_words = [w for w in words if w not in self.stop_words and len(w) > 2]
        
        # Generate n-grams
        phrases = []
        for i in range(len(filtered_words) - phrase_length + 1):
            phrase = ' '.join(filtered_words[i:i + phrase_length])
            phrases.append(phrase)
        
        # Count frequencies
        phrase_freq = Counter(phrases)
        top_phrases = phrase_freq.most_common(num_phrases)
        
        return {
            'method': 'phrase_extraction',
            'phrase_length': phrase_length,
            'phrases': [phrase for phrase, count in top_phrases],
            'frequencies': {phrase: count for phrase, count in top_phrases}
        }
    
    def extract_named_entities(self, text):
        """Extract important entities (names, organizations, locations)"""
        # Simple extraction based on capitalization
        words = text.split()
        entities = []
        
        for i, word in enumerate(words):
            # Look for capitalized words (potential entities)
            if word and word[0].isupper() and not (i == 0 or word.endswith(',')):
                # Check if it's not a common English word
                if word.lower() not in self.stop_words:
                    entities.append(word.rstrip(',.!?;:'))
        
        return {
            'method': 'capitalization_based',
            'entities': list(set(entities)),
            'count': len(set(entities))
        }
    
    def extract_comprehensive(self, text, num_keywords=10):
        """Comprehensive keyword extraction combining multiple methods"""
        simple = self.extract_simple(text, num_keywords)
        scoring = self.extract_with_scores(text, num_keywords)
        phrases = self.extract_phrases(text, 2, num_keywords // 2)
        entities = self.extract_named_entities(text)
        
        return {
            'text': text,
            'simple_keywords': simple,
            'scored_keywords': scoring,
            'phrases': phrases,
            'entities': entities,
            'combined_keywords': list(set(
                simple['keywords'] + 
                scoring['keywords'] + 
                phrases['phrases']
            ))[:num_keywords]
        }
    
    def get_keyword_summary(self, text):
        """Generate keyword summary"""
        result = self.extract_comprehensive(text)
        
        return {
            'total_unique_keywords': len(result['combined_keywords']),
            'top_keywords': result['combined_keywords'][:5],
            'entities_found': len(result['entities']['entities']),
            'summary': f"Found {len(result['combined_keywords'])} unique keywords and {len(result['entities']['entities'])} entities",
            'full_result': result
        }

# Initialize extractor
keyword_extractor = KeywordExtractor()
