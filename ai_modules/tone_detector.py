"""
Tone Detector and Converter Module
Detect and convert text tone (formal, informal, friendly, professional, etc.)
"""
import re
from textblob import TextBlob

class ToneDetector:
    """Detect and convert text tone"""
    
    def __init__(self):
        """Initialize the tone detector"""
        self.tone_characteristics = {
            'formal': {
                'keywords': ['therefore', 'hereby', 'aforementioned', 'consequently', 'moreover'],
                'patterns': [r'\bthus\b', r'\bhowever\b', r'\bfurthermore\b'],
                'contractions': False
            },
            'informal': {
                'keywords': ["gonna", "wanna", "kinda", "sorta", "yep", "nope"],
                'patterns': [r'\b\'m\b', r'\b\'s\b', r'\bwhat\'s\b'],
                'contractions': True
            },
            'friendly': {
                'keywords': ['lovely', 'great', 'awesome', 'cool', 'fantastic', 'wonderful'],
                'patterns': [r'!!!', r'\b:)\b', r'\blove\b'],
                'emoji_usage': True
            },
            'professional': {
                'keywords': ['hereby', 'pursuant', 'regarding', 'furthermore', 'therefore'],
                'patterns': [r'\bstated\b', r'\bconfirm\b', r'\brequest\b'],
                'contractions': False
            },
            'academic': {
                'keywords': ['research', 'analysis', 'furthermore', 'moreover', 'hypothesis'],
                'patterns': [r'\bstudy\b', r'\bevidence\b', r'\bconclusion\b'],
                'citations': True
            },
            'polite': {
                'keywords': ['please', 'thank you', 'kindly', 'appreciate', 'grateful'],
                'patterns': [r'\bif you don\'t mind\b', r'\bwould you\b'],
                'tone': 'respectful'
            }
        }
    
    def detect_tone(self, text):
        """
        Detect the tone of the text
        
        Args:
            text: Input text
        
        Returns:
            Detected tone and confidence score
        """
        tone_scores = {}
        
        for tone, characteristics in self.tone_characteristics.items():
            score = 0
            
            # Check keywords
            keywords = characteristics.get('keywords', [])
            for keyword in keywords:
                if keyword.lower() in text.lower():
                    score += 10
            
            # Check patterns
            patterns = characteristics.get('patterns', [])
            for pattern in patterns:
                if re.search(pattern, text, re.IGNORECASE):
                    score += 5
            
            # Check contractions
            if 'contractions' in characteristics:
                contractions_found = bool(re.search(r"'s|'m|'t|'d|'re|'ve", text))
                if characteristics['contractions'] and contractions_found:
                    score += 10
                elif not characteristics['contractions'] and not contractions_found:
                    score += 5
            
            tone_scores[tone] = score
        
        # Find dominant tone
        max_tone = max(tone_scores, key=tone_scores.get)
        max_score = tone_scores[max_tone]
        confidence = min((max_score / 50) * 100, 100)  # Normalize to 100
        
        return {
            'detected_tone': max_tone,
            'confidence': round(confidence, 1),
            'tone_scores': tone_scores,
            'all_tones': list(tone_scores.keys())
        }
    
    def convert_tone(self, text, target_tone):
        """
        Convert text to target tone
        
        Args:
            text: Input text
            target_tone: Target tone to convert to
        
        Returns:
            Converted text
        """
        if target_tone == 'formal':
            return self._to_formal(text)
        elif target_tone == 'informal':
            return self._to_informal(text)
        elif target_tone == 'friendly':
            return self._to_friendly(text)
        elif target_tone == 'professional':
            return self._to_professional(text)
        elif target_tone == 'academic':
            return self._to_academic(text)
        elif target_tone == 'polite':
            return self._to_polite(text)
        else:
            return text
    
    def _to_formal(self, text):
        """Convert to formal tone"""
        result = text
        
        replacements = {
            r'\bwanna\b': 'want to',
            r'\bgonna\b': 'going to',
            r'\bkinda\b': 'somewhat',
            r'\bsorta\b': 'rather',
            r'\byep\b': 'yes',
            r'\bnope\b': 'no',
            r'\bthings\b': 'matters',
            r'\bstuff\b': 'items',
            r'\bgot\b': 'obtained',
            r"\bwhat's\b": 'what is',
            r"\bit's\b": 'it is'
        }
        
        for pattern, replacement in replacements.items():
            result = re.sub(pattern, replacement, result, flags=re.IGNORECASE)
        
        return {
            'original': text,
            'converted': result,
            'target_tone': 'Formal',
            'tone_shift': 'Increased formality'
        }
    
    def _to_informal(self, text):
        """Convert to informal tone"""
        result = text
        
        replacements = {
            r'\bwant to\b': 'wanna',
            r'\bgoing to\b': 'gonna',
            r'\bsomewhat\b': 'kinda',
            r'\brather\b': 'sorta',
            r'\bobtained\b': 'got',
            r'\bthese matters\b': 'this stuff',
            r'\bexcellent\b': 'awesome',
            r'\bpossible\b': 'maybe'
        }
        
        for pattern, replacement in replacements.items():
            result = re.sub(pattern, replacement, result, flags=re.IGNORECASE)
        
        return {
            'original': text,
            'converted': result,
            'target_tone': 'Informal',
            'tone_shift': 'Increased casualness'
        }
    
    def _to_friendly(self, text):
        """Convert to friendly tone"""
        result = text
        
        replacements = {
            r'\bperfect\b': 'awesome',
            r'\bgood\b': 'great',
            r'\bokay\b': 'cool',
            r'\bnice\b': 'lovely',
            r'\bsatisfactory\b': 'wonderful'
        }
        
        for pattern, replacement in replacements.items():
            result = re.sub(pattern, replacement, result, flags=re.IGNORECASE)
        
        # Add friendly elements
        result = result.replace('!', '! :)')
        
        return {
            'original': text,
            'converted': result,
            'target_tone': 'Friendly',
            'tone_shift': 'Added warmth and enthusiasm'
        }
    
    def _to_professional(self, text):
        """Convert to professional tone"""
        result = self._to_formal(text)['converted']
        
        # Add professional language
        replacements = {
            r'\bthink\b': 'believe',
            r'\bfeel\b': 'consider',
            r'\blook at\b': 'examine',
            r'\bquick\b': 'expedient',
            r'\btry\b': 'attempt'
        }
        
        for pattern, replacement in replacements.items():
            result = re.sub(pattern, replacement, result, flags=re.IGNORECASE)
        
        return {
            'original': text,
            'converted': result,
            'target_tone': 'Professional',
            'tone_shift': 'Enhanced professionalism'
        }
    
    def _to_academic(self, text):
        """Convert to academic tone"""
        result = self._to_formal(text)['converted']
        
        # Add academic language
        replacements = {
            r'\bthink\b': 'argue',
            r'\bshow\b': 'demonstrate',
            r'\bprove\b': 'establish',
            r'\bprobably\b': 'presumably'
        }
        
        for pattern, replacement in replacements.items():
            result = re.sub(pattern, replacement, result, flags=re.IGNORECASE)
        
        return {
            'original': text,
            'converted': result,
            'target_tone': 'Academic',
            'tone_shift': 'Enhanced academic rigor'
        }
    
    def _to_polite(self, text):
        """Convert to polite tone"""
        result = text
        
        # Add polite elements
        if not result.startswith('Please'):
            result = 'Please ' + result
        
        result = result.replace('Do', 'Would you kindly')
        result += ' Thank you for your consideration.'
        
        return {
            'original': text,
            'converted': result,
            'target_tone': 'Polite',
            'tone_shift': 'Added politeness and courtesy'
        }
