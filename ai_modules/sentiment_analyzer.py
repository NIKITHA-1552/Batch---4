"""
Sentiment Analysis Module
Analyze emotions and sentiment in text
"""
from textblob import TextBlob
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer

class SentimentAnalyzer:
    """Analyze sentiment and emotions in text"""
    
    def __init__(self):
        self.vader_analyzer = SentimentIntensityAnalyzer()
    
    def analyze_textblob(self, text):
        """Analyze sentiment using TextBlob"""
        blob = TextBlob(text)
        polarity = blob.sentiment.polarity
        subjectivity = blob.sentiment.subjectivity
        
        # Classify sentiment
        if polarity > 0.1:
            sentiment = 'positive'
        elif polarity < -0.1:
            sentiment = 'negative'
        else:
            sentiment = 'neutral'
        
        return {
            'method': 'TextBlob',
            'sentiment': sentiment,
            'polarity': round(polarity, 3),
            'subjectivity': round(subjectivity, 3)
        }
    
    def analyze_vader(self, text):
        """Analyze sentiment using VADER (Valence Aware Dictionary and sEntiment Reasoner)"""
        scores = self.vader_analyzer.polarity_scores(text)
        
        compound = scores['compound']
        
        # Classify based on compound score
        if compound >= 0.05:
            sentiment = 'positive'
        elif compound <= -0.05:
            sentiment = 'negative'
        else:
            sentiment = 'neutral'
        
        return {
            'method': 'VADER',
            'sentiment': sentiment,
            'compound_score': round(compound, 3),
            'positive': round(scores['pos'], 3),
            'negative': round(scores['neg'], 3),
            'neutral': round(scores['neu'], 3)
        }
    
    def analyze_comprehensive(self, text):
        """Perform comprehensive sentiment analysis using both methods"""
        textblob_result = self.analyze_textblob(text)
        vader_result = self.analyze_vader(text)
        
        # Determine final sentiment (majority vote)
        sentiments = [textblob_result['sentiment'], vader_result['sentiment']]
        final_sentiment = max(set(sentiments), key=sentiments.count)
        
        return {
            'text': text,
            'final_sentiment': final_sentiment,
            'confidence': self._calculate_confidence(textblob_result, vader_result),
            'textblob': textblob_result,
            'vader': vader_result,
            'summary': self._generate_summary(final_sentiment, text)
        }
    
    def _calculate_confidence(self, textblob_result, vader_result):
        """Calculate confidence score"""
        # Both methods agree on sentiment
        if textblob_result['sentiment'] == vader_result['sentiment']:
            return 0.95
        else:
            return 0.70
    
    def _generate_summary(self, sentiment, text):
        """Generate human-readable summary"""
        emoji_map = {
            'positive': '😊',
            'negative': '😔',
            'neutral': '😐'
        }
        
        summary_map = {
            'positive': 'This text expresses positive emotions and optimistic feelings.',
            'negative': 'This text expresses negative emotions and pessimistic feelings.',
            'neutral': 'This text is neutral and does not express strong emotions.'
        }
        
        return f"{emoji_map.get(sentiment, '')} {summary_map.get(sentiment, '')}"
    
    def analyze_sentences(self, text):
        """Analyze sentiment of individual sentences"""
        blob = TextBlob(text)
        results = []
        
        for sentence in blob.sentences:
            polarity = sentence.sentiment.polarity
            
            if polarity > 0.1:
                sentiment = 'positive'
            elif polarity < -0.1:
                sentiment = 'negative'
            else:
                sentiment = 'neutral'
            
            results.append({
                'sentence': str(sentence),
                'sentiment': sentiment,
                'score': round(polarity, 3)
            })
        
        return results

# Initialize analyzer
sentiment_analyzer = SentimentAnalyzer()
