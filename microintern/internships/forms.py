from django import forms
from .models import Internship, Application


class InternshipForm(forms.ModelForm):
    """Form for creating/editing internships"""
    SKILL_CHOICES = [
        ('Python', 'Python'),
        ('JavaScript', 'JavaScript'),
        ('Java', 'Java'),
        ('C++', 'C++'),
        ('Django', 'Django'),
        ('React', 'React'),
        ('Angular', 'Angular'),
        ('Node.js', 'Node.js'),
        ('SQL', 'SQL'),
        ('MongoDB', 'MongoDB'),
        ('Machine Learning', 'Machine Learning'),
        ('Data Science', 'Data Science'),
        ('Web Development', 'Web Development'),
        ('Mobile Development', 'Mobile Development'),
        ('Cloud Computing', 'Cloud Computing'),
        ('DevOps', 'DevOps'),
        ('UI/UX Design', 'UI/UX Design'),
        ('Digital Marketing', 'Digital Marketing'),
        ('Content Writing', 'Content Writing'),
        ('Graphic Design', 'Graphic Design'),
    ]
    
    required_skills = forms.MultipleChoiceField(
        choices=SKILL_CHOICES,
        widget=forms.CheckboxSelectMultiple,
        required=True
    )
    
    class Meta:
        model = Internship
        fields = ['title', 'description', 'required_skills', 'duration', 'is_paid', 'stipend', 'deadline', 'max_applicants']
        widgets = {
            'description': forms.Textarea(attrs={'rows': 5}),
            'deadline': forms.DateInput(attrs={'type': 'date'}),
        }
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # If editing, convert JSON list to form-compatible format
        if self.instance and self.instance.pk and self.instance.required_skills:
            self.initial['required_skills'] = self.instance.required_skills


class ApplicationForm(forms.ModelForm):
    """Form for applying to an internship"""
    class Meta:
        model = Application
        fields = ['cover_letter']
        widgets = {
            'cover_letter': forms.Textarea(attrs={'rows': 4, 'placeholder': 'Why are you interested in this internship?'}),
        }
