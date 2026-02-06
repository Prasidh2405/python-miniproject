"""
Certificate PDF Generator using ReportLab
"""
from reportlab.lib.pagesizes import letter, A4
from reportlab.lib.units import inch
from reportlab.pdfgen import canvas
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import Paragraph
from django.conf import settings
import os
from datetime import datetime


def generate_certificate_pdf(certificate):
    """
    Generate a professional certificate PDF
    
    Args:
        certificate: Certificate model instance
    """
    # Create certificates directory if it doesn't exist
    cert_dir = os.path.join(settings.MEDIA_ROOT, 'certificates')
    os.makedirs(cert_dir, exist_ok=True)
    
    # Generate filename
    filename = f"certificate_{certificate.certificate_id}.pdf"
    filepath = os.path.join(cert_dir, filename)
    
    # Create PDF
    c = canvas.Canvas(filepath, pagesize=A4)
    width, height = A4
    
    # Set up colors
    primary_color = colors.HexColor('#1a237e')  # Deep blue
    accent_color = colors.HexColor('#ffd700')   # Gold
    text_color = colors.HexColor('#333333')
    
    # Draw border
    c.setStrokeColor(primary_color)
    c.setLineWidth(3)
    c.rect(0.5*inch, 0.5*inch, width-inch, height-inch)
    
    # Draw inner border
    c.setStrokeColor(accent_color)
    c.setLineWidth(1)
    c.rect(0.6*inch, 0.6*inch, width-1.2*inch, height-1.2*inch)
    
    # Title
    c.setFont("Helvetica-Bold", 36)
    c.setFillColor(primary_color)
    c.drawCentredString(width/2, height-2*inch, "CERTIFICATE")
    
    c.setFont("Helvetica", 18)
    c.drawCentredString(width/2, height-2.5*inch, "OF COMPLETION")
    
    # Decorative line
    c.setStrokeColor(accent_color)
    c.setLineWidth(2)
    c.line(2*inch, height-2.8*inch, width-2*inch, height-2.8*inch)
    
    # This certifies that text
    c.setFont("Helvetica", 14)
    c.setFillColor(text_color)
    c.drawCentredString(width/2, height-3.5*inch, "This is to certify that")
    
    # Student name (large and bold)
    c.setFont("Helvetica-Bold", 28)
    c.setFillColor(primary_color)
    c.drawCentredString(width/2, height-4.2*inch, certificate.student.full_name)
    
    # Decorative underline
    name_width = c.stringWidth(certificate.student.full_name, "Helvetica-Bold", 28)
    c.setStrokeColor(accent_color)
    c.setLineWidth(1)
    c.line(width/2 - name_width/2, height-4.35*inch, width/2 + name_width/2, height-4.35*inch)
    
    # Completion text
    c.setFont("Helvetica", 14)
    c.setFillColor(text_color)
    c.drawCentredString(width/2, height-5*inch, "has successfully completed the micro-internship")
    
    # Internship title
    c.setFont("Helvetica-Bold", 18)
    c.setFillColor(primary_color)
    c.drawCentredString(width/2, height-5.6*inch, certificate.internship.title)
    
    # Company name
    c.setFont("Helvetica", 14)
    c.setFillColor(text_color)
    c.drawCentredString(width/2, height-6.1*inch, f"at {certificate.internship.company.company_name}")
    
    # Duration and score
    c.setFont("Helvetica", 12)
    duration_text = f"Duration: {certificate.internship.duration}"
    score_text = f"Completion Score: {certificate.completion_score}%"
    
    c.drawCentredString(width/2, height-6.8*inch, duration_text)
    c.drawCentredString(width/2, height-7.1*inch, score_text)
    
    # Issue date
    c.setFont("Helvetica", 11)
    issue_date_str = certificate.issue_date.strftime("%B %d, %Y")
    c.drawCentredString(width/2, height-7.8*inch, f"Issued on: {issue_date_str}")
    
    # Certificate ID
    c.setFont("Helvetica", 9)
    c.setFillColor(colors.gray)
    c.drawCentredString(width/2, height-8.2*inch, f"Certificate ID: {certificate.certificate_id}")
    
    # Signature section
    c.setStrokeColor(text_color)
    c.setLineWidth(0.5)
    
    # Company signature
    sig_y = height - 9.5*inch
    c.line(1.5*inch, sig_y, 3.5*inch, sig_y)
    c.setFont("Helvetica", 10)
    c.setFillColor(text_color)
    c.drawCentredString(2.5*inch, sig_y - 0.3*inch, certificate.internship.company.company_name)
    c.setFont("Helvetica", 9)
    c.drawCentredString(2.5*inch, sig_y - 0.55*inch, "Company Representative")
    
    # Platform signature
    c.line(width-3.5*inch, sig_y, width-1.5*inch, sig_y)
    c.setFont("Helvetica", 10)
    c.drawCentredString(width-2.5*inch, sig_y - 0.3*inch, "MicroIntern Platform")
    c.setFont("Helvetica", 9)
    c.drawCentredString(width-2.5*inch, sig_y - 0.55*inch, "Platform Administrator")
    
    # Footer
    c.setFont("Helvetica-Oblique", 8)
    c.setFillColor(colors.gray)
    c.drawCentredString(width/2, 0.8*inch, "This certificate validates the completion of a micro-internship program")
    c.drawCentredString(width/2, 0.6*inch, "MicroIntern © 2026 - Connecting Students with Opportunities")
    
    # Save PDF
    c.save()
    
    # Update certificate model with PDF path
    certificate.pdf_path = f'certificates/{filename}'
    certificate.save()
    
    return filepath
