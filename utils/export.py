"""
Export utilities for PDF and DOCX formats
"""
from docx import Document
from reportlab.lib.pagesizes import letter, A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak, Table, TableStyle
from reportlab.lib import colors
from datetime import datetime
import os

class ExportManager:
    """Export generated text to various formats"""
    
    @staticmethod
    def export_to_pdf(content, filename, title="WordFlow AI Generated Content"):
        """Export content to PDF"""
        try:
            filepath = os.path.join('exports', filename)
            
            # Create PDF document
            doc = SimpleDocTemplate(filepath, pagesize=letter)
            styles = getSampleStyleSheet()
            story = []
            
            # Add title
            title_style = ParagraphStyle(
                'CustomTitle',
                parent=styles['Heading1'],
                fontSize=24,
                textColor=colors.HexColor('#1e3c72'),
                spaceAfter=30,
                alignment=1  # CENTER
            )
            story.append(Paragraph(title, title_style))
            story.append(Spacer(1, 0.3 * inch))
            
            # Add metadata
            metadata_style = ParagraphStyle(
                'Metadata',
                parent=styles['Normal'],
                fontSize=10,
                textColor=colors.grey,
                spaceAfter=20
            )
            story.append(Paragraph(f"<b>Generated on:</b> {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}", 
                                 metadata_style))
            story.append(Paragraph(f"<b>Source:</b> WordFlow AI Platform", metadata_style))
            story.append(Spacer(1, 0.2 * inch))
            
            # Add content
            content_style = ParagraphStyle(
                'CustomContent',
                parent=styles['Normal'],
                fontSize=12,
                leading=16,
                spaceAfter=12
            )
            
            # Split content into paragraphs
            paragraphs = content.split('\n\n')
            for para in paragraphs:
                if para.strip():
                    story.append(Paragraph(para, content_style))
                    story.append(Spacer(1, 0.1 * inch))
            
            # Build PDF
            doc.build(story)
            
            return {
                'success': True,
                'filepath': filepath,
                'message': f'PDF exported successfully to {filepath}'
            }
        except Exception as e:
            return {'success': False, 'error': str(e)}
    
    @staticmethod
    def export_to_docx(content, filename, title="WordFlow AI Generated Content"):
        """Export content to DOCX"""
        try:
            filepath = os.path.join('exports', filename)
            
            doc = Document()
            
            # Add title
            title_paragraph = doc.add_heading(title, 0)
            title_paragraph.paragraph_format.alignment = 1  # CENTER
            
            # Add metadata
            metadata = doc.add_paragraph()
            metadata.add_run('Generated on: ').bold = True
            metadata.add_run(datetime.now().strftime('%Y-%m-%d %H:%M:%S'))
            
            metadata2 = doc.add_paragraph()
            metadata2.add_run('Source: ').bold = True
            metadata2.add_run('WordFlow AI Platform')
            
            doc.add_paragraph()  # Blank line
            
            # Add content
            paragraphs = content.split('\n\n')
            for para in paragraphs:
                if para.strip():
                    doc.add_paragraph(para)
            
            # Save document
            doc.save(filepath)
            
            return {
                'success': True,
                'filepath': filepath,
                'message': f'DOCX exported successfully to {filepath}'
            }
        except Exception as e:
            return {'success': False, 'error': str(e)}
    
    @staticmethod
    def export_to_txt(content, filename):
        """Export content to plain text"""
        try:
            filepath = os.path.join('exports', filename)
            
            with open(filepath, 'w', encoding='utf-8') as f:
                f.write(f"WordFlow AI Generated Content\n")
                f.write(f"Generated on: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
                f.write(f"{'=' * 60}\n\n")
                f.write(content)
            
            return {
                'success': True,
                'filepath': filepath,
                'message': f'Text file exported successfully to {filepath}'
            }
        except Exception as e:
            return {'success': False, 'error': str(e)}
    
    @staticmethod
    def export_analysis_report(analysis_data, filename):
        """Export comprehensive analysis report"""
        try:
            filepath = os.path.join('exports', filename)
            
            doc = Document()
            doc.add_heading('WordFlow AI Analysis Report', 0)
            
            # Metadata
            doc.add_paragraph(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
            doc.add_paragraph()
            
            # Analysis sections
            if 'sentiment' in analysis_data:
                doc.add_heading('Sentiment Analysis', 1)
                sentiment = analysis_data['sentiment']
                doc.add_paragraph(f"Overall Sentiment: {sentiment.get('final_sentiment', 'N/A').upper()}")
                doc.add_paragraph(f"Confidence: {sentiment.get('confidence', 0)}%")
                doc.add_paragraph()
            
            if 'grammar' in analysis_data:
                doc.add_heading('Grammar Analysis', 1)
                grammar = analysis_data['grammar']
                doc.add_paragraph(f"Grammar Score: {grammar.get('score', 0)}/100")
                doc.add_paragraph(f"Errors Found: {grammar.get('errors_found', 0)}")
                doc.add_paragraph()
            
            if 'keywords' in analysis_data:
                doc.add_heading('Keywords Extracted', 1)
                keywords = analysis_data['keywords']
                doc.add_paragraph(f"Top Keywords: {', '.join(keywords.get('combined_keywords', [])[:10])}")
                doc.add_paragraph()
            
            doc.save(filepath)
            
            return {
                'success': True,
                'filepath': filepath,
                'message': 'Analysis report exported successfully'
            }
        except Exception as e:
            return {'success': False, 'error': str(e)}

# Ensure exports directory exists
os.makedirs('exports', exist_ok=True)
