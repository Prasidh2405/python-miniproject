from django.db import models
from django.core.validators import FileExtensionValidator, MinValueValidator, MaxValueValidator
from tasks.models import Task
from accounts.models import StudentProfile


class Submission(models.Model):
    """Student submission for a task"""
    STATUS_CHOICES = (
        ('submitted', 'Submitted'),
        ('under_review', 'Under Review'),
        ('evaluated', 'Evaluated'),
    )
    
    task = models.ForeignKey(Task, on_delete=models.CASCADE, related_name='submissions')
    student = models.ForeignKey(StudentProfile, on_delete=models.CASCADE, related_name='submissions')
    file = models.FileField(upload_to='submissions/')
    submission_date = models.DateTimeField(auto_now_add=True)
    score = models.IntegerField(
        null=True,
        blank=True,
        validators=[MinValueValidator(0)]
    )
    feedback = models.TextField(blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='submitted')
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        unique_together = ('task', 'student')
        ordering = ['-submission_date']
    
    def __str__(self):
        return f"{self.student.full_name} - {self.task.title}"
    
    def is_late(self):
        """Check if submission was late"""
        return self.submission_date > self.task.deadline
    
    def get_percentage(self):
        """Get score as percentage"""
        if self.score is not None and self.task.max_score and self.task.max_score > 0:
            return round((float(self.score) / self.task.max_score) * 100, 1)
        return 0.0
