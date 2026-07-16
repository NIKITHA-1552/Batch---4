"""
Contradiction Detector Module
Detect contradictions, conflicting statements, and similar statements between texts
"""
from textblob import TextBlob
import re

class ContradictionDetector:
    """Detect contradictions and conflicting statements in text"""
    
    def __init__(self):
        """Initialize the contradiction detector"""
        self.contradiction_patterns = {
            'negation_conflict': [
                (r'is\s+', 'is not'),
                (r'was\s+', 'was not'),
                (r'can\s+', 'cannot'),
                (r'will\s+', 'will not'),
                (r'should\s+', 'should not'),
                (r'must\s+', 'must not')
            ],
            'opposite_terms': {
                'yes': 'no',
                'true': 'false',
                'right': 'wrong',
                'good': 'bad',
                'big': 'small',
                'hot': 'cold',
                'fast': 'slow',
                'increase': 'decrease',
                'begin': 'end',
                'always': 'never'
            }
        }
    
    def detect_contradictions(self, text1, text2):
        """
        Detect contradictions between two texts
        
        Args:
            text1: First paragraph/text
            text2: Second paragraph/text
        
        Returns:
            Contradictions found and confidence scores
        """
        contradictions = []
        confidence_scores = []
        
        # Check for direct negation conflicts
        blob1 = TextBlob(text1)
        blob2 = TextBlob(text2)
        
        words1 = set(w.lower() for w in text1.split())
        words2 = set(w.lower() for w in text2.split())
        
        # Check for opposite terms
        for term, opposite in self.contradiction_patterns['opposite_terms'].items():
            if term in words1 and opposite in words2:
                contradictions.append({
                    'type': 'Term Opposition',
                    'term1': term,
                    'term2': opposite,
                    'text1_excerpt': text1[:100],
                    'text2_excerpt': text2[:100],
                    'confidence': 85
                })
                confidence_scores.append(85)
            elif opposite in words1 and term in words2:
                contradictions.append({
                    'type': 'Term Opposition',
                    'term1': opposite,
                    'term2': term,
                    'text1_excerpt': text1[:100],
                    'text2_excerpt': text2[:100],
                    'confidence': 85
                })
                confidence_scores.append(85)
        
        # Check for negation conflicts
        has_negation1 = bool(re.search(r'\b(not|no|never|none|cannot|isn\'t|doesn\'t|won\'t)\b', text1, re.IGNORECASE))
        has_negation2 = bool(re.search(r'\b(not|no|never|none|cannot|isn\'t|doesn\'t|won\'t)\b', text2, re.IGNORECASE))
        
        if has_negation1 and not has_negation2:
            contradictions.append({
                'type': 'Negation Conflict',
                'description': 'One text negates while the other affirms',
                'text1_excerpt': text1[:100],
                'text2_excerpt': text2[:100],
                'confidence': 65
            })
            confidence_scores.append(65)
        
        # Calculate overall contradiction score
        overall_confidence = sum(confidence_scores) / len(confidence_scores) if confidence_scores else 0
        
        return {
            'paragraph1_length': len(text1.split()),
            'paragraph2_length': len(text2.split()),
            'contradictions_found': len(contradictions),
            'contradictions': contradictions,
            'overall_confidence': round(overall_confidence, 1),
            'summary': self._generate_contradiction_summary(contradictions)
        }
    
    def detect_conflicting_statements(self, text1, text2):
        """
        Detect conflicting statements (broader than contradictions)
        
        Args:
            text1: First text
            text2: Second text
        
        Returns:
            Conflicting statements found
        """
        conflicts = []
        
        # Extract key statements
        sentences1 = text1.split('.')
        sentences2 = text2.split('.')
        
        for sent1 in sentences1:
            for sent2 in sentences2:
                if sent1.strip() and sent2.strip():
                    # Check similarity
                    similarity = self._calculate_similarity(sent1, sent2)
                    
                    if similarity > 0.6 and self._are_conflicting(sent1, sent2):
                        conflicts.append({
                            'statement1': sent1.strip()[:100],
                            'statement2': sent2.strip()[:100],
                            'similarity': round(similarity, 2),
                            'conflict_type': 'Statement Conflict'
                        })
        
        return {
            'total_conflicts': len(conflicts),
            'conflicts': conflicts[:5],  # Top 5 conflicts
            'conflict_percentage': (len(conflicts) / (len(sentences1) + len(sentences2)) * 100) if (sentences1 + sentences2) else 0
        }
    
    def detect_similar_statements(self, text1, text2):
        """
        Detect similar statements between two texts
        
        Args:
            text1: First text
            text2: Second text
        
        Returns:
            Similar statements found
        """
        similarities = []
        
        sentences1 = text1.split('.')
        sentences2 = text2.split('.')
        
        for sent1 in sentences1:
            for sent2 in sentences2:
                if sent1.strip() and sent2.strip():
                    similarity = self._calculate_similarity(sent1, sent2)
                    
                    if similarity > 0.7:  # High similarity threshold
                        similarities.append({
                            'statement1': sent1.strip()[:100],
                            'statement2': sent2.strip()[:100],
                            'similarity_score': round(similarity, 2),
                            'match_percentage': round(similarity * 100, 1)
                        })
        
        return {
            'total_similar_statements': len(similarities),
            'similar_statements': similarities[:5],  # Top 5 similar
            'similarity_summary': self._generate_similarity_summary(similarities)
        }
    
    def _calculate_similarity(self, text1, text2):
        """Calculate similarity between two texts using simple word overlap"""
        words1 = set(w.lower() for w in text1.split())
        words2 = set(w.lower() for w in text2.split())
        
        if not words1 or not words2:
            return 0
        
        intersection = len(words1 & words2)
        union = len(words1 | words2)
        
        return intersection / union if union > 0 else 0
    
    def _are_conflicting(self, sent1, sent2):
        """Check if two statements are conflicting"""
        # Check for opposite terms or negation patterns
        has_opposite = False
        
        for term, opposite in self.contradiction_patterns['opposite_terms'].items():
            if (term in sent1.lower() and opposite in sent2.lower()) or \
               (opposite in sent1.lower() and term in sent2.lower()):
                has_opposite = True
                break
        
        # Check for negation patterns
        has_negation1 = bool(re.search(r'\b(not|no|never)\b', sent1, re.IGNORECASE))
        has_negation2 = bool(re.search(r'\b(not|no|never)\b', sent2, re.IGNORECASE))
        
        return has_opposite or (has_negation1 != has_negation2)
    
    def _generate_contradiction_summary(self, contradictions):
        """Generate summary of contradictions"""
        if not contradictions:
            return "No contradictions detected"
        
        summary = f"Found {len(contradictions)} potential contradiction(s):\n"
        for i, cont in enumerate(contradictions[:3], 1):
            if 'term1' in cont:
                summary += f"{i}. '{cont['term1']}' vs '{cont['term2']}'\n"
        
        return summary
    
    def _generate_similarity_summary(self, similarities):
        """Generate summary of similarities"""
        if not similarities:
            return "No similar statements found"
        
        avg_similarity = sum(s['similarity_score'] for s in similarities) / len(similarities) if similarities else 0
        
        return f"Found {len(similarities)} similar statement(s) with average similarity of {round(avg_similarity, 2)}"
    
    def generate_detailed_report(self, text1, text2):
        """
        Generate comprehensive analysis report
        
        Args:
            text1: First text
            text2: Second text
        
        Returns:
            Detailed analysis report
        """
        report = {
            'text1_length': len(text1.split()),
            'text2_length': len(text2.split()),
            'contradictions': self.detect_contradictions(text1, text2),
            'conflicting_statements': self.detect_conflicting_statements(text1, text2),
            'similar_statements': self.detect_similar_statements(text1, text2),
            'overall_analysis': self._generate_overall_analysis(text1, text2)
        }
        return report
    
    def _generate_overall_analysis(self, text1, text2):
        """Generate overall analysis"""
        contradictions = self.detect_contradictions(text1, text2)
        similarities = self.detect_similar_statements(text1, text2)
        
        if contradictions['contradictions_found'] > 0:
            verdict = "Contradictory"
            suggestion = "The two texts contain contradictory statements. Review and clarify."
        elif similarities['total_similar_statements'] > 0:
            verdict = "Largely Similar"
            suggestion = "The texts are largely similar with some variations."
        else:
            verdict = "Complementary"
            suggestion = "The texts appear to complement each other without contradiction."
        
        return {
            'verdict': verdict,
            'suggestion': suggestion,
            'confidence': contradictions['overall_confidence']
        }
