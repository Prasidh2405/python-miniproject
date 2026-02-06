from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Internship, Application
from .forms import InternshipForm, ApplicationForm
from matching.engine import calculate_match_score


def internship_list(request):
    """List all active internships"""
    internships = Internship.objects.filter(is_active=True).select_related('company')
    
    # If student, calculate match scores
    if request.user.is_authenticated and request.user.role == 'student':
        try:
            student_profile = request.user.student_profile
            from matching.engine import rank_internships_for_student
            internships = rank_internships_for_student(student_profile)
        except:
            pass
    
    context = {
        'internships': internships,
    }
    
    return render(request, 'internships/internship_list.html', context)


def internship_detail(request, pk):
    """View internship details"""
    internship = get_object_or_404(Internship, pk=pk)
    
    # Check if student has already applied
    has_applied = False
    application = None
    match_score = None
    
    if request.user.is_authenticated and request.user.role == 'student':
        try:
            student_profile = request.user.student_profile
            application = Application.objects.filter(internship=internship, student=student_profile).first()
            has_applied = application is not None
            
            # Calculate match score
            match_score = calculate_match_score(student_profile, internship)
        except:
            pass
    
    context = {
        'internship': internship,
        'has_applied': has_applied,
        'application': application,
        'match_score': match_score,
    }
    
    return render(request, 'internships/internship_detail.html', context)


@login_required
def create_internship(request):
    """Create new internship (company only)"""
    if request.user.role != 'company':
        messages.error(request, 'Only companies can post internships.')
        return redirect('internship_list')
    
    try:
        company_profile = request.user.company_profile
    except:
        messages.error(request, 'Please complete your company profile first.')
        return redirect('create_company_profile')
    
    if request.method == 'POST':
        form = InternshipForm(request.POST)
        if form.is_valid():
            internship = form.save(commit=False)
            internship.company = company_profile
            internship.save()
            messages.success(request, 'Internship posted successfully!')
            return redirect('internship_detail', pk=internship.pk)
    else:
        form = InternshipForm()
    
    return render(request, 'internships/internship_form.html', {'form': form, 'edit': False})


@login_required
def edit_internship(request, pk):
    """Edit internship (company only)"""
    internship = get_object_or_404(Internship, pk=pk)
    
    # Check if user owns this internship
    if request.user.role != 'company' or internship.company != request.user.company_profile:
        messages.error(request, 'You do not have permission to edit this internship.')
        return redirect('internship_detail', pk=pk)
    
    if request.method == 'POST':
        form = InternshipForm(request.POST, instance=internship)
        if form.is_valid():
            form.save()
            messages.success(request, 'Internship updated successfully!')
            return redirect('internship_detail', pk=pk)
    else:
        form = InternshipForm(instance=internship)
    
    return render(request, 'internships/internship_form.html', {'form': form, 'edit': True, 'internship': internship})


@login_required
def delete_internship(request, pk):
    """Delete internship (company only)"""
    internship = get_object_or_404(Internship, pk=pk)
    
    # Check if user owns this internship
    if request.user.role != 'company' or internship.company != request.user.company_profile:
        messages.error(request, 'You do not have permission to delete this internship.')
        return redirect('internship_detail', pk=pk)
    
    if request.method == 'POST':
        internship.delete()
        messages.success(request, 'Internship deleted successfully!')
        return redirect('dashboard')
    
    return render(request, 'internships/internship_confirm_delete.html', {'internship': internship})


@login_required
def apply_internship(request, pk):
    """Apply for an internship (student only)"""
    if request.user.role != 'student':
        messages.error(request, 'Only students can apply for internships.')
        return redirect('internship_detail', pk=pk)
    
    internship = get_object_or_404(Internship, pk=pk)
    student_profile = request.user.student_profile
    
    # Check if already applied
    if Application.objects.filter(internship=internship, student=student_profile).exists():
        messages.warning(request, 'You have already applied for this internship.')
        return redirect('internship_detail', pk=pk)
    
    if request.method == 'POST':
        form = ApplicationForm(request.POST)
        if form.is_valid():
            application = form.save(commit=False)
            application.internship = internship
            application.student = student_profile
            
            # Calculate and store match score
            match_score = calculate_match_score(student_profile, internship)
            application.match_score = match_score
            
            application.save()
            messages.success(request, f'Application submitted successfully! Match Score: {match_score}%')
            return redirect('internship_detail', pk=pk)
    else:
        form = ApplicationForm()
    
    # Calculate match score for display
    match_score = calculate_match_score(student_profile, internship)
    
    context = {
        'form': form,
        'internship': internship,
        'match_score': match_score,
    }
    
    return render(request, 'internships/application_form.html', context)


@login_required
def view_applicants(request, pk):
    """View applicants for an internship (company only)"""
    if request.user.role != 'company':
        messages.error(request, 'Only companies can view applicants.')
        return redirect('internship_detail', pk=pk)
    
    internship = get_object_or_404(Internship, pk=pk)
    
    # Check if user owns this internship
    if internship.company != request.user.company_profile:
        messages.error(request, 'You do not have permission to view applicants for this internship.')
        return redirect('internship_detail', pk=pk)
    
    applications = Application.objects.filter(internship=internship).select_related('student__user')
    
    context = {
        'internship': internship,
        'applications': applications,
    }
    
    return render(request, 'internships/applicants.html', context)


@login_required
def update_application_status(request, pk, status):
    """Update application status (company only)"""
    if request.user.role != 'company':
        messages.error(request, 'Permission denied.')
        return redirect('dashboard')
    
    application = get_object_or_404(Application, pk=pk)
    
    # Check if user owns this internship
    if application.internship.company != request.user.company_profile:
        messages.error(request, 'Permission denied.')
        return redirect('dashboard')
    
    if status in ['accepted', 'rejected']:
        application.status = status
        application.save()
        messages.success(request, f'Application {status}!')
    
    return redirect('view_applicants', pk=application.internship.pk)
