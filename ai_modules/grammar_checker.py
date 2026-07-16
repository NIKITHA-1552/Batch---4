"""
Grammar Correction Module
Detect and suggest grammar improvements using TextBlob
"""
from textblob import TextBlob

try:
    import language_tool_python
    HAS_LANGUAGE_TOOL = True
except ImportError:
    HAS_LANGUAGE_TOOL = False

class GrammarChecker:
    """Check and correct grammar in text"""
    
    def __init__(self, language='en-US'):
        """Initialize grammar checker"""
        self.has_tool = HAS_LANGUAGE_TOOL
        if HAS_LANGUAGE_TOOL:
            try:
                self.tool = language_tool_python.LanguageTool(language)
            except Exception as e:
                print(f"Warning: Grammar tool initialization error: {e}")
                self.has_tool = False
    
    def check_grammar(self, text):
        """Check grammar and return errors"""
        if self.has_tool and hasattr(self, 'tool'):
            matches = self.tool.check(text)
            errors = []
            
            for match in matches:
                error_data = {
                    'message': match.msg,
                    'rule_id': match.ruleId,
                    'category': match.category,
                    'start': match.offset,
                    'end': match.offset + match.length,
                    'error_text': match.matchedText,
                    'suggestions': match.replacements[:3] if match.replacements else [],
                    'context': self._get_context(text, match.offset, match.length)
                }
                errors.append(error_data)
            
            # Generate corrected text
            corrected_text = self._apply_corrections(text, matches)
            
            return {
                'original_text': text,
                'corrected_text': corrected_text,
                'errors_found': len(errors),
                'errors': errors,
                'score': self._calculate_score(len(errors), len(text.split()))
            }
        else:
            # Fallback: Use TextBlob for basic spell checking
            blob = TextBlob(text)
            corrected = str(blob.correct())
            
            return {
                'original_text': text,
                'corrected_text': corrected,
                'errors_found': 0,
                'errors': [],
                'score': 85.0,
                'note': 'Using simplified grammar check (LanguageTool not available)'
            }
    
    def _get_context(self, text, offset, length, context_length=20):
        """Get surrounding context of error"""
        start = max(0, offset - context_length)
        end = min(len(text), offset + length + context_length)
        return text[start:end]
    
    def _apply_corrections(self, text, matches):
        """Apply automatic corrections to text"""
        if not matches:
            return text
        
        # Sort matches by offset in reverse to avoid index shifting
        sorted_matches = sorted(matches, key=lambda x: x.offset, reverse=True)
        
        corrected = text
        for match in sorted_matches:
            if match.replacements:
                # Use first suggestion for auto-correction
                correction = match.replacements[0]
                corrected = (corrected[:match.offset] + 
                           correction + 
                           corrected[match.offset + match.length:])
        
        return corrected
    
    def _calculate_score(self, error_count, word_count):
        """Calculate grammar score (0-100)"""
        if word_count == 0:
            return 100
        
        error_ratio = error_count / word_count
        score = max(0, 100 - (error_ratio * 100))
        return round(score, 2)
    
    def suggest_improvements(self, text):
        """Suggest grammar improvements with detailed explanations"""
        result = self.check_grammar(text)
        
        improvements = []
        for error in result.get('errors', []):
            improvement = {
                'type': 'grammar',
                'error': error['error_text'],
                'explanation': error['message'],
                'suggestions': error['suggestions'],
                'severity': self._get_severity(error.get('category', 'GRAMMAR')),
                'context': error['context']
            }
            improvements.append(improvement)
        
        return {
            'text': text,
            'improvements': improvements,
            'total_issues': len(improvements),
            'grammar_score': result['score'],
            'corrected_text': result['corrected_text']
        }
    
    def _get_severity(self, category):
        """Determine error severity"""
        severity_map = {
            'GRAMMAR': 'high',
            'SPELLING': 'high',
            'TYPO': 'medium',
            'PUNCTUATION': 'medium',
            'STYLE': 'low',
            'WHITESPACE': 'low'
        }
        return severity_map.get(category, 'medium')

# Initialize checker
grammar_checker = GrammarChecker() if HAS_LANGUAGE_TOOL else GrammarChecker()
