"""
Speech and Presentation Generator Module
Generate speeches and presentations for various occasions
"""

class SpeechGenerator:
    """Generate speeches and presentations for various durations and topics"""
    
    def __init__(self):
        """Initialize the speech generator"""
        self.speech_structures = {
            '1_minute': {
                'word_count': 150,
                'sections': ['opening', 'main_point', 'conclusion']
            },
            '3_minute': {
                'word_count': 375,
                'sections': ['introduction', 'point_1', 'point_2', 'point_3', 'conclusion']
            },
            '5_minute': {
                'word_count': 625,
                'sections': ['hook', 'intro', 'body_1', 'body_2', 'body_3', 'call_to_action', 'conclusion']
            },
            '10_minute': {
                'word_count': 1250,
                'sections': ['opening', 'context', 'main_1', 'main_2', 'main_3', 'evidence', 'implications', 'conclusion']
            }
        }
    
    def generate_1_minute_speech(self, topic):
        """Generate a 1-minute speech"""
        speech = f"""Good day everyone!

Today, I want to talk about {topic}.

{topic.title()} is increasingly important in our modern world. It impacts our daily lives and shapes our future.

The key takeaway is simple: we need to recognize its importance and take action.

Thank you for your attention!"""
        
        return self._format_speech(speech, '1 Minute Speech', 1, topic)
    
    def generate_3_minute_speech(self, topic):
        """Generate a 3-minute speech"""
        speech = f"""Good morning/afternoon everyone,

Today, I'm excited to discuss {topic} - a subject that truly matters.

Introduction:
Let me start with a brief overview. {topic.title()} has become increasingly significant in recent times.

Key Points:
First, we need to understand what makes {topic} so important. It affects various aspects of our lives.

Second, the impact of {topic} is visible in multiple sectors. From business to personal development, its relevance is undeniable.

Third, the future of {topic} holds tremendous potential for growth and innovation.

In conclusion, {topic} deserves our attention and commitment. By understanding and embracing it, we can create better opportunities.

Thank you for your time!"""
        
        return self._format_speech(speech, '3 Minute Speech', 3, topic)
    
    def generate_seminar_content(self, topic, target_audience):
        """Generate seminar content"""
        content = f"""SEMINAR: {topic.upper()}
Target Audience: {target_audience}

=== MODULE 1: INTRODUCTION ===
Welcome to this seminar on {topic}. This session is designed for {target_audience}.

Learning Objectives:
- Understand the fundamentals of {topic}
- Explore practical applications
- Learn best practices and strategies

=== MODULE 2: CORE CONCEPTS ===
The foundation of {topic} rests on several key principles:

1. Definition and Scope
{topic.title()} encompasses a wide range of practices and principles.

2. Historical Context
The evolution of {topic} has been marked by continuous innovation.

3. Current Trends
Today's landscape shows significant developments in {topic}.

=== MODULE 3: PRACTICAL APPLICATIONS ===
Real-world examples demonstrate the effectiveness of {topic}:

Case Study 1: Implementation Success
Organizations implementing {topic} have seen remarkable results.

Case Study 2: Best Practices
Key practices that work well include proper planning, execution, and monitoring.

=== MODULE 4: INTERACTIVE DISCUSSION ===
Now, let's open the floor for questions and discussion.

=== MODULE 5: CONCLUSION & RESOURCES ===
Key Takeaways:
- {topic.title()} is essential for success
- Continuous learning is crucial
- Practical application matters most

Resources for Further Learning:
- Recommended books and articles
- Online courses and certifications
- Industry associations and networks

Thank you for attending!"""
        
        return {
            'type': 'Seminar Content',
            'topic': topic,
            'audience': target_audience,
            'duration': '90 minutes (flexible)',
            'content': content,
            'sections': 5
        }
    
    def generate_presentation_script(self, title, main_topics, num_slides=10):
        """Generate a presentation script"""
        script = f"""PRESENTATION SCRIPT: {title.upper()}
Number of Slides: {num_slides}

=== SLIDE 1: TITLE SLIDE ===
[Speaker Notes]
Start with a warm greeting. Make eye contact with the audience.
Brief introduction: state your name and role.
Mention what you'll be covering today.

Slide Content:
- Title: {title}
- Subtitle: Your role/organization
- Date

=== SLIDE 2: AGENDA ===
[Speaker Notes]
Walk through what you'll cover today.
Highlight key takeaways.
Mention the duration and Q&A at the end.

Slide Content:
- Overview of main points
- Expected outcomes
- Time allocation

"""
        
        for i, topic in enumerate(main_topics[:min(num_slides-2, len(main_topics))], 3):
            script += f"""=== SLIDE {i}: {topic.upper()} ===
[Speaker Notes]
Explain this point in detail.
Use the slide as a visual aid, not a script.
Connect to the overall theme.

Slide Content:
- Main idea: {topic}
- Supporting points (2-3 bullet points)
- Visual elements or examples

"""
        
        script += f"""=== SLIDE {num_slides}: CLOSING ===
[Speaker Notes]
Summarize the key points.
Reiterate the main message.
Thank the audience and open for questions.

Slide Content:
- Key Takeaways
- Contact information
- Thank You slide"""
        
        return {
            'type': 'Presentation Script',
            'title': title,
            'slides': num_slides,
            'topics': main_topics,
            'script': script
        }
    
    def generate_college_presentation(self, subject, topic, num_slides=8):
        """Generate a college presentation"""
        presentation = f"""COLLEGE PRESENTATION
Subject: {subject}
Topic: {topic}
Slides: {num_slides}

=== SLIDE 1: TITLE ===
{topic.upper()}
Student Name
{subject} Course
Date

=== SLIDE 2: OBJECTIVES ===
What you will learn:
- Overview of {topic}
- Key concepts and theories
- Practical applications
- Critical analysis

=== SLIDE 3: INTRODUCTION ===
Background Information:
- Historical context
- Why this topic matters
- Current relevance

=== SLIDE 4-6: MAIN CONTENT ===
Detailed explanation of {topic}:
- Primary sources and research
- Key findings and data
- Analysis and interpretation

=== SLIDE 7: CONCLUSION ===
Summary of Key Points:
- Main takeaways
- Implications
- Future prospects

=== SLIDE 8: Q&A ===
Open discussion
References and citations
Thank you!"""
        
        return {
            'type': 'College Presentation',
            'subject': subject,
            'topic': topic,
            'slides': num_slides,
            'presentation': presentation
        }
    
    def _format_speech(self, speech_text, speech_type, duration, topic):
        """Format and return speech"""
        return {
            'type': speech_type,
            'topic': topic,
            'duration': f'{duration} minute{"s" if duration > 1 else ""}',
            'speech': speech_text,
            'word_count': len(speech_text.split()),
            'estimated_delivery_time': duration,
            'tips': [
                'Practice pronunciation and pacing',
                'Make eye contact with audience',
                'Use hand gestures naturally',
                'Modulate your voice for emphasis',
                'Pause for effect',
                'Engage the audience'
            ]
        }
