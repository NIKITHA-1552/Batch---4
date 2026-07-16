"""
Text Summarization Module
Generate summaries of longer texts
"""
import re
from collections import Counter
import nltk
from nltk.corpus import stopwords
from nltk.tokenize import sent_tokenize

try:
    nltk.data.find('tokenizers/punkt')
except LookupError:
    nltk.download('punkt')

class TextSummarizer:
    """Summarize text content"""
    
    def __init__(self):
        self.stop_words = set(stopwords.words('english'))
    
    def extractive_summary(self, text, num_sentences=3):
        """Generate extractive summary (select important sentences)"""
        sentences = sent_tokenize(text)
        
        if len(sentences) <= num_sentences:
            return {
                'method': 'extractive',
                'summary': text,
                'reduction': '0% (text too short)',
                'sentences_selected': len(sentences),
                'original_sentences': len(sentences)
            }
        
        # Calculate sentence scores
        words = re.findall(r'\b\w+\b', text.lower())
        word_freq = Counter([w for w in words if w not in self.stop_words])
        
        sentence_scores = {}
        for i, sentence in enumerate(sentences):
            words_in_sentence = re.findall(r'\b\w+\b', sentence.lower())
            score = sum(word_freq.get(word, 0) for word in words_in_sentence if word not in self.stop_words)
            sentence_scores[i] = score
        
        # Select top sentences maintaining order
        top_sentences_idx = sorted(
            sorted(sentence_scores.items(), key=lambda x: x[1], reverse=True)[:num_sentences],
            key=lambda x: x[0]
        )
        summary = ' '.join([sentences[i] for i, _ in top_sentences_idx])
        
        reduction = round(100 * (1 - len(summary) / len(text)), 1)
        
        return {
            'method': 'extractive',
            'summary': summary,
            'original_text_length': len(text),
            'summary_length': len(summary),
            'reduction_percentage': f"{reduction}%",
            'sentences_selected': num_sentences,
            'total_sentences': len(sentences)
        }
    
    def abstractive_summary_simple(self, text, num_sentences=2):
        """Generate simple abstractive summary"""
        # Extract key sentences and create a compact version
        sentences = sent_tokenize(text)
        
        if len(sentences) <= num_sentences:
            return {
                'method': 'abstractive_simple',
                'summary': text,
                'note': 'Text too short for summarization'
            }
        
        # Get first and last sentences (common pattern)
        summary_sentences = [sentences[0]]
        
        if num_sentences > 1:
            summary_sentences.append(sentences[-1])
        
        summary = ' '.join(summary_sentences[:num_sentences])
        
        return {
            'method': 'abstractive_simple',
            'summary': summary,
            'compression_ratio': round(len(summary) / len(text) * 100, 1),
            'original_length': len(text),
            'summary_length': len(summary)
        }
    
    def bullet_point_summary(self, text, num_points=5):
        """Create bullet point summary"""
        sentences = sent_tokenize(text)
        
        if len(sentences) < num_points:
            num_points = len(sentences)
        
        # Calculate scores
        words = re.findall(r'\b\w+\b', text.lower())
        word_freq = Counter([w for w in words if w not in self.stop_words])
        
        sentence_scores = {}
        for i, sentence in enumerate(sentences):
            words_in_sentence = re.findall(r'\b\w+\b', sentence.lower())
            score = sum(word_freq.get(word, 0) for word in words_in_sentence)
            sentence_scores[i] = score
        
        top_sentences_idx = [i for i, _ in sorted(sentence_scores.items(), 
                                                   key=lambda x: x[1], 
                                                   reverse=True)[:num_points]]
        
        bullet_points = [sentences[i].strip() for i in sorted(top_sentences_idx)]
        
        return {
            'method': 'bullet_points',
            'bullet_points': bullet_points,
            'num_points': len(bullet_points)
        }
    
    def create_outline(self, text):
        """Create hierarchical outline of text"""
        sentences = sent_tokenize(text)
        
        outline = {
            'level_1': sentences[0] if sentences else "No content",
            'key_points': sentences[1:min(4, len(sentences))],
            'conclusion': sentences[-1] if len(sentences) > 1 else ""
        }
        
        return outline
    
    def summarize_comprehensive(self, text, summary_ratio=0.33):
        """Comprehensive summarization"""
        sentences = sent_tokenize(text)
        target_sentences = max(1, round(len(sentences) * summary_ratio))
        
        extractive = self.extractive_summary(text, target_sentences)
        bullet_points = self.bullet_point_summary(text, target_sentences)
        outline = self.create_outline(text)
        
        return {
            'original_text_length': len(text),
            'original_sentences': len(sentences),
            'extractive_summary': extractive,
            'bullet_points': bullet_points,
            'outline': outline,
            'summary_ratio': f"{summary_ratio * 100}%"
        }

# Initialize summarizer
text_summarizer = TextSummarizer()
