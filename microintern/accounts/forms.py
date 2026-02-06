from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import User, StudentProfile, CompanyProfile


class UserRegistrationForm(UserCreationForm):
    """User registration with role selection"""
    email = forms.EmailField(required=True)
    role = forms.ChoiceField(choices=[('student', 'Student'), ('company', 'Company')])
    
    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2', 'role']


class StudentProfileForm(forms.ModelForm):
    """Student profile form with skill selection"""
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
    
    skills = forms.MultipleChoiceField(
        choices=SKILL_CHOICES,
        widget=forms.CheckboxSelectMultiple,
        required=True
    )
    
    class Meta:
        model = StudentProfile
        fields = ['full_name', 'skills', 'education', 'resume', 'phone', 'bio', 'profile_picture']
        widgets = {
            'education': forms.Textarea(attrs={'rows': 4}),
            'bio': forms.Textarea(attrs={'rows': 3}),
        }
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # If editing, convert JSON list to form-compatible format
        if self.instance and self.instance.pk and self.instance.skills:
            self.initial['skills'] = self.instance.skills


class CompanyProfileForm(forms.ModelForm):
    """Company profile form"""
    class Meta:
        model = CompanyProfile
        fields = ['company_name', 'domain', 'description', 'website', 'logo', 'location']
        widgets = {
            'description': forms.Textarea(attrs={'rows': 4}),
        }
