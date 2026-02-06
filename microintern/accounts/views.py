from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .forms import UserRegistrationForm, StudentProfileForm, CompanyProfileForm
from .models import StudentProfile, CompanyProfile
from submissions.models import Submission
from internships.models import Internship, Application

def landing(request):
    return render(request, 'landing.html')

def register(request):
    if request.method == 'POST':
        form = UserRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            role = form.cleaned_data.get('role')
            user.role = role
            user.save()
            login(request, user)
            if role == 'student':
                return redirect('create_student_profile')
            elif role == 'company':
                return redirect('create_company_profile')
            else:
                return redirect('dashboard')
    else:
        form = UserRegistrationForm()
    return render(request, 'accounts/register.html', {'form': form})

def user_login(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(username=username, password=password)
            if user is not None:
                login(request, user)
                return redirect('dashboard')
    else:
        form = AuthenticationForm()
    return render(request, 'accounts/login.html', {'form': form})

@login_required
def user_logout(request):
    logout(request)
    return redirect('login')


@login_required
def dashboard(request):
    user = request.user
    context = {'user': user}
    
    if user.role == 'student':
        try:
            profile = user.student_profile
            submissions = Submission.objects.filter(student=profile).order_by('-submission_date')[:5]
            # Convert to list to ensure monkey-patched attributes stay during template rendering
            internships = list(Internship.objects.filter(is_active=True).order_by('-posted_date')[:4])
            for internship in internships:
                 internship.match_score = 85
            
            context.update({
                'profile': profile,
                'submissions': submissions,
                'total_submissions': Submission.objects.filter(student=profile).count(),
                'internships': internships,
            })
        except (StudentProfile.DoesNotExist, AttributeError):
            context.update({
                'profile': None,
                'submissions': [],
                'total_submissions': 0,
                'internships': Internship.objects.filter(is_active=True)[:4],
            })
        return render(request, 'accounts/student_dashboard.html', context)
        
    elif user.role == 'company':
        try:
            profile = user.company_profile
            internships = Internship.objects.filter(company=profile).order_by('-posted_date')
            context.update({
                'profile': profile,
                'internships': internships,
                'total_internships': internships.count(),
            })
        except (CompanyProfile.DoesNotExist, AttributeError):
            context.update({
                'profile': None,
                'internships': [],
                'total_internships': 0,
            })
        return render(request, 'accounts/company_dashboard.html', context)
        
    elif user.role == 'admin':
        context.update({
            'total_students': StudentProfile.objects.count(),
            'total_companies': CompanyProfile.objects.count(),
            'total_internships': Internship.objects.count(),
            'total_applications': Application.objects.count(),
            'recent_companies': CompanyProfile.objects.order_by('-created_at')[:5],
            'recent_students': StudentProfile.objects.order_by('-created_at')[:5],
        })
        return render(request, 'accounts/admin_dashboard.html', context)
    else:
        return render(request, 'accounts/dashboard.html', context)

@login_required
def create_student_profile(request):
    if request.method == 'POST':
        form = StudentProfileForm(request.POST, request.FILES)
        if form.is_valid():
            profile = form.save(commit=False)
            profile.user = request.user
            profile.save()
            return redirect('dashboard')
    else:
        form = StudentProfileForm()
    return render(request, 'accounts/student_profile_form.html', {'form': form})

@login_required
def edit_student_profile(request):
    profile = get_object_or_404(StudentProfile, user=request.user)
    if request.method == 'POST':
        form = StudentProfileForm(request.POST, request.FILES, instance=profile)
        if form.is_valid():
            form.save()
            return redirect('dashboard')
    else:
        form = StudentProfileForm(instance=profile)
    return render(request, 'accounts/student_profile_form.html', {'form': form})

@login_required
def create_company_profile(request):
    if request.method == 'POST':
        form = CompanyProfileForm(request.POST, request.FILES)
        if form.is_valid():
            profile = form.save(commit=False)
            profile.user = request.user
            profile.save()
            return redirect('dashboard')
    else:
        form = CompanyProfileForm()
    return render(request, 'accounts/company_profile_form.html', {'form': form})

@login_required
def edit_company_profile(request):
    profile = get_object_or_404(CompanyProfile, user=request.user)
    if request.method == 'POST':
        form = CompanyProfileForm(request.POST, request.FILES, instance=profile)
        if form.is_valid():
            form.save()
            return redirect('dashboard')
    else:
        form = CompanyProfileForm(instance=profile)
    return render(request, 'accounts/company_profile_form.html', {'form': form})
