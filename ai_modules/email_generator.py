"""
Email Generator Module
Generate professional emails for various purposes
"""
import random
from datetime import datetime

class EmailGenerator:
    """Generate professional emails for various purposes"""
    
    def __init__(self):
        """Initialize the email generator"""
        self.email_templates = {
            'leave_letter': {
                'subject': 'Leave Request',
                'template': """Dear {recipient},

I am writing to request leave from {start_date} to {end_date} for {reason}.

During my absence, I will ensure all my pending work is completed or handed over to {colleague}. I have prepared documentation for ongoing projects to ensure smooth operations.

I appreciate your consideration and will be reachable for any urgent matters via email.

Thank you for approving my request.

Best regards,
{sender_name}"""
            },
            'complaint_letter': {
                'subject': 'Service Complaint',
                'template': """Dear {recipient},

I am writing to formally lodge a complaint regarding {complaint_subject} on {date}.

{complaint_details}

This has caused {impact}. I believe this issue needs immediate attention and resolution.

I would appreciate a prompt response and appropriate action to resolve this matter.

Thank you for your attention.

Yours faithfully,
{sender_name}"""
            },
            'business_email': {
                'subject': 'Business Proposal/Inquiry',
                'template': """Dear {recipient},

I hope this email finds you well. I am reaching out regarding {purpose}.

{details}

I believe this could be mutually beneficial and would like to discuss further. Please let me know your availability for a meeting.

Looking forward to hearing from you.

Best regards,
{sender_name}"""
            },
            'thank_you_email': {
                'subject': 'Thank You',
                'template': """Dear {recipient},

Thank you so much for {reason}. I truly appreciate your {quality} and support.

{personal_message}

I am grateful for the opportunity to {opportunity} and look forward to continued collaboration.

Thank you again for everything.

Best regards,
{sender_name}"""
            },
            'job_application_email': {
                'subject': 'Application for {position} Position',
                'template': """Dear Hiring Manager,

I am writing to express my strong interest in the {position} position at {company}.

With {years} years of experience in {field}, I am confident in my ability to contribute significantly to your team. My skills in {skills} align well with your job requirements.

I have attached my resume and cover letter for your review. I would welcome the opportunity to discuss how I can add value to {company}.

Thank you for considering my application. I look forward to hearing from you.

Best regards,
{sender_name}"""
            }
        }
    
    def generate_leave_letter(self, recipient, start_date, end_date, reason, colleague, sender_name):
        """Generate a leave request letter"""
        template = self.email_templates['leave_letter']['template']
        
        email_body = template.format(
            recipient=recipient,
            start_date=start_date,
            end_date=end_date,
            reason=reason,
            colleague=colleague,
            sender_name=sender_name
        )
        
        return {
            'type': 'Leave Letter',
            'subject': self.email_templates['leave_letter']['subject'],
            'body': email_body,
            'timestamp': datetime.now().isoformat()
        }
    
    def generate_complaint_letter(self, recipient, subject, details, impact, sender_name):
        """Generate a complaint letter"""
        template = self.email_templates['complaint_letter']['template']
        
        email_body = template.format(
            recipient=recipient,
            complaint_subject=subject,
            date=datetime.now().strftime('%Y-%m-%d'),
            complaint_details=details,
            impact=impact,
            sender_name=sender_name
        )
        
        return {
            'type': 'Complaint Letter',
            'subject': self.email_templates['complaint_letter']['subject'],
            'body': email_body,
            'timestamp': datetime.now().isoformat()
        }
    
    def generate_business_email(self, recipient, purpose, details, sender_name):
        """Generate a business email"""
        template = self.email_templates['business_email']['template']
        
        email_body = template.format(
            recipient=recipient,
            purpose=purpose,
            details=details,
            sender_name=sender_name
        )
        
        return {
            'type': 'Business Email',
            'subject': self.email_templates['business_email']['subject'],
            'body': email_body,
            'timestamp': datetime.now().isoformat()
        }
    
    def generate_thank_you_email(self, recipient, reason, quality, personal_message, opportunity, sender_name):
        """Generate a thank you email"""
        template = self.email_templates['thank_you_email']['template']
        
        email_body = template.format(
            recipient=recipient,
            reason=reason,
            quality=quality,
            personal_message=personal_message,
            opportunity=opportunity,
            sender_name=sender_name
        )
        
        return {
            'type': 'Thank You Email',
            'subject': self.email_templates['thank_you_email']['subject'],
            'body': email_body,
            'timestamp': datetime.now().isoformat()
        }
    
    def generate_job_application_email(self, position, company, years, field, skills, sender_name):
        """Generate a job application email"""
        template = self.email_templates['job_application_email']['template']
        
        email_body = template.format(
            position=position,
            company=company,
            years=years,
            field=field,
            skills=skills,
            sender_name=sender_name
        )
        
        subject = self.email_templates['job_application_email']['subject'].format(position=position)
        
        return {
            'type': 'Job Application Email',
            'subject': subject,
            'body': email_body,
            'timestamp': datetime.now().isoformat()
        }
    
    def get_email_types(self):
        """Get list of available email types"""
        return list(self.email_templates.keys())
