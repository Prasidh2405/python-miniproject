from django.db import models
from accounts.models import StudentProfile
from internships.models import Internship


class Certificate(models.Model):
    """Certificate for completed internships"""
    student = models.ForeignKey(StudentProfile, on_delete=models.CASCADE, related_name='certificates')
    internship = models.ForeignKey(Internship, on_delete=models.CASCADE, related_name='certificates')
    issue_date = models.DateField(auto_now_add=True)
    pdf_path = models.FileField(upload_to='certificates/', blank=True, null=True)
    completion_score = models.DecimalField(max_digits=5, decimal_places=2, help_text="Average score percentage")
    certificate_id = models.CharField(max_length=50, unique=True, blank=True)
    
    class Meta:
        unique_together = ('student', 'internship')
        ordering = ['-issue_date']
    
    def __str__(self):
        return f"Certificate - {self.student.full_name} - {self.internship.title}"
    
    def save(self, *args, **kwargs):
        if not self.certificate_id:
            # Generate unique certificate ID
            import uuid
            self.certificate_id = f"CERT-{uuid.uuid4().hex[:8].upper()}"
        super().save(*args, **kwargs)
