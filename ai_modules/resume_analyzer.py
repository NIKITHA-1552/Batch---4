"""
Resume Analyzer Module
Analyze resumes for ATS compatibility, skills, grammar, etc.
"""
import re
from textblob import TextBlob

class ResumeAnalyzer:
    """Analyze resumes for quality, ATS compatibility, and improvements"""
    
    def __init__(self):
        """Initialize the resume analyzer"""
        self.common_ats_keywords = [
            'education', 'experience', 'skills', 'projects', 'certifications',
            'email', 'phone', 'linkedin', 'github', 'summary', 'objective'
        ]
        
        self.in_demand_skills = [
            'Python', 'JavaScript', 'Java', 'C++', 'SQL', 'AWS', 'Docker',
            'React', 'Node.js', 'MongoDB', 'Git', 'Machine Learning',
            'Data Analysis', 'Communication', 'Leadership', 'Problem Solving'
        ]
    
    def calculate_ats_score(self, text):
        """
        Calculate ATS compatibility score
        
        Args:
            text: Resume text
        
        Returns:
            ATS score and analysis
        """
        score = 0
        max_score = 100
        
        checks = {
            'has_contact_info': self._check_contact_info(text),
            'has_education': 'education' in text.lower(),
            'has_experience': 'experience' in text.lower() or 'worked' in text.lower(),
            'has_skills': 'skills' in text.lower() or 'technical' in text.lower(),
            'has_summary': 'summary' in text.lower() or 'objective' in text.lower(),
            'no_special_characters': not bool(re.search(r'[✓✗★○●]', text)),
            'proper_formatting': self._check_formatting(text),
            'has_dates': bool(re.search(r'\d{4}', text)),
            'readable_fonts': True,  # Assuming text format
            'mobile_friendly': len(text) < 5000
        }
        
        # Calculate score
        for check, result in checks.items():
            if result:
                score += 10
        
        return {
            'ats_score': score,
            'max_score': max_score,
            'percentage': (score / max_score) * 100,
            'checks': checks
        }
    
    def _check_contact_info(self, text):
        """Check if resume has contact information"""
        has_email = bool(re.search(r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b', text))
        has_phone = bool(re.search(r'\b\d{3}[-.]?\d{3}[-.]?\d{4}\b', text))
        return has_email or has_phone
    
    def _check_formatting(self, text):
        """Check if resume has proper formatting"""
        sections = text.count('\n\n')
        return sections >= 3  # At least 3 sections
    
    def analyze_skills(self, text):
        """
        Analyze skills in resume
        
        Returns:
            Found skills and missing in-demand skills
        """
        found_skills = []
        missing_skills = []
        
        for skill in self.in_demand_skills:
            if skill.lower() in text.lower():
                found_skills.append(skill)
            else:
                missing_skills.append(skill)
        
        return {
            'found_skills': found_skills,
            'found_count': len(found_skills),
            'missing_skills': missing_skills[:5],  # Top 5 missing
            'missing_count': len(missing_skills),
            'skills_coverage': (len(found_skills) / len(self.in_demand_skills)) * 100
        }
    
    def check_grammar(self, text):
        """Check grammar and spelling errors"""
        blob = TextBlob(text)
        corrected = str(blob.correct())
        
        errors = []
        if text != corrected:
            # Count potential errors
            errors_count = sum(1 for a, b in zip(text.split(), corrected.split()) if a != b)
            errors.append({
                'type': 'Spelling/Grammar',
                'count': errors_count,
                'suggestion': 'Review grammar and spelling carefully'
            })
        
        return {
            'total_errors': len(errors),
            'errors': errors,
            'grammar_quality': 'Excellent' if len(errors) == 0 else 'Good' if len(errors) < 3 else 'Needs Review'
        }
    
    def generate_suggestions(self, text):
        """Generate improvement suggestions"""
        suggestions = []
        
        # Check for weak action verbs
        weak_verbs = ['helped', 'worked', 'did', 'made']
        strong_verbs = ['spearheaded', 'orchestrated', 'engineered', 'optimized', 'accelerated']
        
        for verb in weak_verbs:
            if verb in text.lower():
                suggestions.append(f"Replace '{verb}' with stronger action verbs like: {', '.join(strong_verbs[:3])}")
        
        # Check for quantifiable achievements
        if not re.search(r'\d+%|\$\d+K?|#\d+', text):
            suggestions.append("Add quantifiable achievements (e.g., increased sales by 25%, reduced costs by $50K)")
        
        # Check for professional summary
        if 'summary' not in text.lower() and 'objective' not in text.lower():
            suggestions.append("Add a professional summary at the top of your resume")
        
        # Check for keywords
        keyword_count = sum(1 for keyword in self.in_demand_skills if keyword.lower() in text.lower())
        if keyword_count < 5:
            suggestions.append("Include more relevant industry keywords to improve ATS score")
        
        # Check for bullet points
        bullet_count = text.count('•') + text.count('-') + text.count('*')
        if bullet_count < 5:
            suggestions.append("Use bullet points to organize information clearly")
        
        return {
            'total_suggestions': len(suggestions),
            'suggestions': suggestions
        }
    
    def generate_resume_report(self, text):
        """Generate comprehensive resume analysis report"""
        report = {
            'ats_score': self.calculate_ats_score(text),
            'skills_analysis': self.analyze_skills(text),
            'grammar_check': self.check_grammar(text),
            'improvements': self.generate_suggestions(text),
            'overall_quality': self._calculate_overall_quality(text),
            'professional_tips': [
                "Keep your resume to 1-2 pages",
                "Use consistent formatting throughout",
                "Include measurable accomplishments",
                "Tailor your resume to the job description",
                "Use a clean, readable font",
                "Proofread multiple times",
                "Include LinkedIn profile link",
                "List technical skills prominently"
            ]
        }
        return report
    
    def _calculate_overall_quality(self, text):
        """Calculate overall resume quality score"""
        ats = self.calculate_ats_score(text)['percentage']
        skills = self.analyze_skills(text)['skills_coverage']
        grammar = 100 if self.check_grammar(text)['total_errors'] == 0 else 85
        
        overall = (ats * 0.4 + skills * 0.3 + grammar * 0.3)
        
        if overall >= 85:
            quality = 'Excellent'
        elif overall >= 70:
            quality = 'Good'
        elif overall >= 50:
            quality = 'Fair'
        else:
            quality = 'Needs Improvement'
        
        return {
            'score': round(overall, 1),
            'max_score': 100,
            'quality': quality,
            'percentage': round(overall, 1)
        }
