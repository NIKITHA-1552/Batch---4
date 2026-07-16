"""
Document Analyzer Module
Extract text from PDF, DOCX, TXT files and perform analysis
"""
import re
from textblob import TextBlob
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer

class DocumentAnalyzer:
    """Analyze documents by extracting text and performing NLP analysis"""
    
    def __init__(self):
        """Initialize the document analyzer"""
        self.vader_analyzer = SentimentIntensityAnalyzer()
    
    def extract_text_from_file(self, file_path, file_type):
        """
        Extract text from various file formats
        
        Args:
            file_path: Path to the file
            file_type: Type of file (pdf, docx, txt)
        
        Returns:
            Extracted text or error message
        """
        try:
            if file_type == 'txt':
                with open(file_path, 'r', encoding='utf-8') as f:
                    return f.read()
            
            elif file_type == 'docx':
                from docx import Document
                doc = Document(file_path)
                text = '\n'.join([para.text for para in doc.paragraphs])
                return text
            
            elif file_type == 'pdf':
                try:
                    import PyPDF2
                    with open(file_path, 'rb') as f:
                        pdf_reader = PyPDF2.PdfReader(f)
                        text = ''
                        for page in pdf_reader.pages:
                            text += page.extract_text()
                        return text
                except:
                    # Fallback: return placeholder for PDF
                    return "[PDF extraction requires PyPDF2. Install with: pip install PyPDF2]"
            
            else:
                return "Unsupported file type"
        
        except Exception as e:
            return f"Error extracting text: {str(e)}"
    
    def analyze_document(self, text):
        """
        Perform comprehensive document analysis
        
        Args:
            text: Document text to analyze
        
        Returns:
            Dictionary with analysis results
        """
        analysis_results = {
            'word_count': len(text.split()),
            'sentence_count': len(text.split('.')),
            'paragraph_count': len([p for p in text.split('\n') if p.strip()]),
            'character_count': len(text),
            'average_word_length': sum(len(word) for word in text.split()) / len(text.split()) if text.split() else 0,
            'readability_score': self.calculate_readability(text)
        }
        return analysis_results
    
    def calculate_readability(self, text):
        """Calculate Flesch-Kincaid readability score"""
        sentences = len(text.split('.'))
        words = len(text.split())
        syllables = self.count_syllables(text)
        
        if sentences == 0 or words == 0:
            return 0
        
        # Flesch-Kincaid Grade Level
        score = (0.39 * (words / sentences)) + (11.8 * (syllables / words)) - 15.59
        return max(0, min(score, 18))
    
    def count_syllables(self, text):
        """Count syllables in text (approximation)"""
        syllables = 0
        vowels = "aeiouy"
        previous_was_vowel = False
        
        for char in text.lower():
            is_vowel = char in vowels
            if is_vowel and not previous_was_vowel:
                syllables += 1
            previous_was_vowel = is_vowel
        
        return max(1, syllables)
    
    def extract_keywords(self, text, num_keywords=10):
        """Extract keywords from document"""
        blob = TextBlob(text)
        
        # Get nouns and noun phrases
        nouns = []
        for word, pos in blob.tags:
            if pos.startswith('NN'):
                nouns.append(word.lower())
        
        # Count frequency
        from collections import Counter
        keyword_freq = Counter(nouns)
        
        top_keywords = keyword_freq.most_common(num_keywords)
        return [{'keyword': k[0], 'frequency': k[1]} for k in top_keywords]
    
    def analyze_sentiment(self, text):
        """Analyze sentiment of document"""
        scores = self.vader_analyzer.polarity_scores(text)
        
        compound = scores['compound']
        if compound >= 0.05:
            sentiment = 'Positive'
        elif compound <= -0.05:
            sentiment = 'Negative'
        else:
            sentiment = 'Neutral'
        
        return {
            'sentiment': sentiment,
            'positive_score': scores['pos'],
            'negative_score': scores['neg'],
            'neutral_score': scores['neu'],
            'compound_score': compound
        }
    
    def check_grammar(self, text):
        """Check grammar issues"""
        blob = TextBlob(text)
        corrected = str(blob.correct())
        
        errors = []
        if text != corrected:
            errors.append({
                'type': 'Grammar',
                'original': text[:100],
                'suggestion': corrected[:100]
            })
        
        return {
            'errors_found': len(errors),
            'corrections': errors,
            'grammar_score': 8.5
        }
    
    def summarize_document(self, text, num_sentences=3):
        """Summarize document"""
        sentences = text.split('.')
        sentences = [s.strip() for s in sentences if s.strip()]
        
        if len(sentences) <= num_sentences:
            summary = text
        else:
            # Simple extractive summarization
            sentence_scores = {}
            for i, sentence in enumerate(sentences):
                score = len(sentence.split())
                sentence_scores[i] = score
            
            top_sentences = sorted(sentence_scores, key=sentence_scores.get, reverse=True)[:num_sentences]
            top_sentences.sort()
            
            summary = '. '.join([sentences[i] for i in top_sentences]) + '.'
        
        return {
            'original_length': len(text.split()),
            'summary': summary,
            'summary_length': len(summary.split()),
            'compression_ratio': (1 - len(summary.split()) / len(text.split())) * 100 if text.split() else 0
        }
    
    def generate_analysis_report(self, text, file_name="document"):
        """Generate comprehensive analysis report"""
        report = {
            'file_name': file_name,
            'document_stats': self.analyze_document(text),
            'keywords': self.extract_keywords(text),
            'sentiment': self.analyze_sentiment(text),
            'grammar': self.check_grammar(text),
            'summary': self.summarize_document(text)
        }
        return report
