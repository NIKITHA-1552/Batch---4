"""
Question Generator Module
Generate questions for MCQs, interviews, exams, etc.
"""
import random

class QuestionGenerator:
    """Generate various types of questions for educational and professional purposes"""
    
    def __init__(self):
        """Initialize the question generator"""
        self.question_templates = {
            'mcq': {
                'template': 'What is the most accurate definition of {topic}?',
                'options': ['Option A', 'Option B', 'Option C', 'Option D']
            },
            'viva': {
                'template': 'Explain the concept of {topic} and its importance.',
                'follow_ups': ['Can you provide an example?', 'How does this apply in practice?']
            },
            'interview': {
                'template': 'Tell us about your experience with {topic}.',
                'follow_ups': ['What challenges did you face?', 'What did you learn?']
            },
            'short_answer': {
                'template': 'Briefly describe {topic} in 2-3 sentences.',
                'expected_points': 3
            },
            'long_answer': {
                'template': 'Discuss {topic} in detail, covering its historical background, current applications, and future prospects.',
                'expected_points': 5
            }
        }
    
    def generate_mcqs(self, topic, num_questions=5):
        """Generate Multiple Choice Questions"""
        questions = []
        
        for i in range(num_questions):
            question = {
                'id': i + 1,
                'type': 'MCQ',
                'question': f'Question {i+1}: What aspect of {topic} is most significant?',
                'options': [
                    f'Option A: The theoretical framework of {topic}',
                    f'Option B: The practical applications of {topic}',
                    f'Option C: The historical evolution of {topic}',
                    f'Option D: All of the above'
                ],
                'correct_answer': 'D',
                'explanation': f'All aspects of {topic} are important for a complete understanding.'
            }
            questions.append(question)
        
        return {
            'type': 'Multiple Choice Questions (MCQs)',
            'topic': topic,
            'total_questions': num_questions,
            'questions': questions,
            'difficulty_level': 'Mixed',
            'estimated_time': f'{num_questions * 2} minutes'
        }
    
    def generate_viva_questions(self, topic, num_questions=5):
        """Generate Viva Questions (oral examination)"""
        questions = []
        
        base_questions = [
            f'Define and explain {topic} with relevant examples.',
            f'What are the key advantages and disadvantages of {topic}?',
            f'How has {topic} evolved over the years?',
            f'What practical applications does {topic} have in real world?',
            f'Can you compare and contrast different aspects of {topic}?'
        ]
        
        for i, q in enumerate(base_questions[:num_questions], 1):
            question = {
                'id': i,
                'type': 'Viva',
                'question': q,
                'expected_depth': 'Detailed explanation required',
                'follow_up_questions': [
                    'Can you provide specific examples?',
                    'How does this connect to other concepts?',
                    'What is your personal perspective on this?'
                ]
            }
            questions.append(question)
        
        return {
            'type': 'Viva Questions',
            'topic': topic,
            'total_questions': len(questions),
            'questions': questions,
            'difficulty_level': 'Advanced',
            'tips': [
                'Think before answering',
                'Provide detailed explanations',
                'Use examples and case studies',
                'Be ready for follow-up questions'
            ]
        }
    
    def generate_interview_questions(self, topic, num_questions=5):
        """Generate Interview Questions"""
        questions = []
        
        base_questions = [
            f'What is your experience and expertise in {topic}?',
            f'Describe a challenging project related to {topic}. How did you handle it?',
            f'What skills do you consider essential for working with {topic}?',
            f'How do you stay updated with latest trends in {topic}?',
            f'What mistakes have you learned from while working with {topic}?'
        ]
        
        for i, q in enumerate(base_questions[:num_questions], 1):
            question = {
                'id': i,
                'type': 'Interview',
                'question': q,
                'evaluation_criteria': ['Clarity', 'Experience', 'Problem-solving', 'Communication'],
                'ideal_answer_length': '2-3 minutes'
            }
            questions.append(question)
        
        return {
            'type': 'Interview Questions',
            'topic': topic,
            'total_questions': len(questions),
            'questions': questions,
            'difficulty_level': 'Professional',
            'tips': [
                'Use the STAR method (Situation, Task, Action, Result)',
                'Provide specific examples',
                'Show your problem-solving approach',
                'Demonstrate your passion for the field'
            ]
        }
    
    def generate_short_answer_questions(self, topic, num_questions=5):
        """Generate Short Answer Questions"""
        questions = []
        
        base_questions = [
            f'What is the definition of {topic}?',
            f'List 3 key characteristics of {topic}.',
            f'Why is {topic} important?',
            f'Provide an example of {topic} in real life.',
            f'What are the main components of {topic}?'
        ]
        
        for i, q in enumerate(base_questions[:num_questions], 1):
            question = {
                'id': i,
                'type': 'Short Answer',
                'question': q,
                'expected_length': '2-3 sentences',
                'marks': 5
            }
            questions.append(question)
        
        return {
            'type': 'Short Answer Questions',
            'topic': topic,
            'total_questions': len(questions),
            'total_marks': len(questions) * 5,
            'questions': questions,
            'time_limit': f'{num_questions * 3} minutes'
        }
    
    def generate_long_answer_questions(self, topic, num_questions=3):
        """Generate Long Answer Questions"""
        questions = []
        
        base_questions = [
            f'Discuss {topic} comprehensively, covering its definition, history, applications, and future prospects.',
            f'Analyze the importance and impact of {topic} on modern society and business.',
            f'Compare and contrast different perspectives and approaches to {topic}.'
        ]
        
        for i, q in enumerate(base_questions[:num_questions], 1):
            question = {
                'id': i,
                'type': 'Long Answer',
                'question': q,
                'expected_length': '500+ words',
                'required_sections': [
                    'Introduction',
                    'Body with multiple points',
                    'Examples and case studies',
                    'Conclusion'
                ],
                'marks': 15
            }
            questions.append(question)
        
        return {
            'type': 'Long Answer Questions',
            'topic': topic,
            'total_questions': len(questions),
            'total_marks': len(questions) * 15,
            'questions': questions,
            'time_limit': f'{num_questions * 20} minutes'
        }
