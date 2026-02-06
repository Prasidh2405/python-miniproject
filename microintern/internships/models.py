from django.db import models
from accounts.models import CompanyProfile, StudentProfile


class Internship(models.Model):
    """Internship model for company postings"""
    company = models.ForeignKey(CompanyProfile, on_delete=models.CASCADE, related_name='internships')
    title = models.CharField(max_length=200)
    description = models.TextField()
    required_skills = models.JSONField(default=list, help_text="List of required skills")
    duration = models.CharField(max_length=100, help_text="e.g., 2 weeks, 1 month")
    stipend = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    is_paid = models.BooleanField(default=False)
    posted_date = models.DateTimeField(auto_now_add=True)
    deadline = models.DateField(null=True, blank=True)
    is_active = models.BooleanField(default=True)
    max_applicants = models.IntegerField(default=10)
    
    class Meta:
        ordering = ['-posted_date']
    
    def __str__(self):
        return f"{self.title} - {self.company.company_name}"
    
    def get_required_skills_display(self):
        """Return required skills as comma-separated string"""
        return ", ".join(self.required_skills) if self.required_skills else "No specific skills"
    
    def get_applicant_count(self):
        """Get number of applicants"""
        return self.applications.count()


class Application(models.Model):
    """Student application for an internship"""
    STATUS_CHOICES = (
        ('pending', 'Pending'),
        ('accepted', 'Accepted'),
        ('rejected', 'Rejected'),
    )
    
    internship = models.ForeignKey(Internship, on_delete=models.CASCADE, related_name='applications')
    student = models.ForeignKey(StudentProfile, on_delete=models.CASCADE, related_name='applications')
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='pending')
    applied_date = models.DateTimeField(auto_now_add=True)
    cover_letter = models.TextField(blank=True)
    match_score = models.DecimalField(max_digits=5, decimal_places=2, default=0.00)
    
    class Meta:
        unique_together = ('internship', 'student')
        ordering = ['-match_score', '-applied_date']
    
    def __str__(self):
        return f"{self.student.full_name} -> {self.internship.title}"
