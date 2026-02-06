from django import forms
from .models import Task


class TaskForm(forms.ModelForm):
    """Form for creating/editing tasks"""
    class Meta:
        model = Task
        fields = ['title', 'description', 'deadline', 'max_score']
        widgets = {
            'description': forms.Textarea(attrs={'rows': 4}),
            'deadline': forms.DateTimeInput(attrs={'type': 'datetime-local'}),
        }
