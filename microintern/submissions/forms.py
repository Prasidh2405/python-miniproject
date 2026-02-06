from django import forms
from .models import Submission


class SubmissionForm(forms.ModelForm):
    """Form for submitting task files"""
    class Meta:
        model = Submission
        fields = ['file']
        widgets = {
            'file': forms.FileInput(attrs={'accept': '.pdf,.doc,.docx,.zip,.png,.jpg'}),
        }


class EvaluationForm(forms.ModelForm):
    """Form for evaluating submissions"""
    class Meta:
        model = Submission
        fields = ['score', 'feedback', 'status']
        widgets = {
            'feedback': forms.Textarea(attrs={'rows': 4, 'placeholder': 'Provide constructive feedback...'}),
            'score': forms.NumberInput(attrs={'min': 0, 'max': 100}),
        }
