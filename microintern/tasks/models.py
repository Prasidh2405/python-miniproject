from django.db import models
from internships.models import Internship
from accounts.models import StudentProfile


class Task(models.Model):
    """Task assigned by company for an internship"""
    internship = models.ForeignKey(Internship, on_delete=models.CASCADE, related_name='tasks')
    title = models.CharField(max_length=200)
    description = models.TextField()
    deadline = models.DateTimeField()
    max_score = models.IntegerField(default=100)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['deadline']
    
    def __str__(self):
        return f"{self.title} - {self.internship.title}"
    
    def is_overdue(self):
        """Check if task is overdue"""
        from django.utils import timezone
        return timezone.now() > self.deadline
