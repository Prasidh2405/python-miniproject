from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.utils import timezone
from .models import Submission
from .forms import SubmissionForm, EvaluationForm
from tasks.models import Task


@login_required
def submission_list(request):
    """List submissions for current user"""
    if request.user.role == 'student':
        student_profile = request.user.student_profile
        submissions = Submission.objects.filter(student=student_profile).select_related('task__internship')
    elif request.user.role == 'company':
        company_profile = request.user.company_profile
        # Get submissions for company's internships
        from internships.models import Internship
        internships = Internship.objects.filter(company=company_profile)
        submissions = Submission.objects.filter(
task__internship__in=internships
        ).select_related('task', 'student')
    else:
        submissions = Submission.objects.none()
    
    context = {
        'submissions': submissions,
    }
    
    return render(request, 'submissions/submission_list.html', context)


@login_required
def submission_detail(request, pk):
    """View submission details"""
    submission = get_object_or_404(Submission, pk=pk)
    
    # Check permissions
    can_view = False
    if request.user.role == 'student' and submission.student.user == request.user:
        can_view = True
    elif request.user.role == 'company' and submission.task.internship.company == request.user.company_profile:
        can_view = True
    
    if not can_view:
        messages.error(request, 'Permission denied.')
        return redirect('submission_list')
    
    context = {
        'submission': submission,
    }
    
    return render(request, 'submissions/submission_detail.html', context)


@login_required
def create_submission(request, task_id):
    """Submit file for a task (student only)"""
    if request.user.role != 'student':
        messages.error(request, 'Only students can submit tasks.')
        return redirect('task_list')
    
    task = get_object_or_404(Task, pk=task_id)
    student_profile = request.user.student_profile
    
    # Check if student has access to this task
    from internships.models import Application
    application = Application.objects.filter(
        student=student_profile,
        internship=task.internship,
        status='accepted'
    ).first()
    
    if not application:
        messages.error(request, 'You do not have access to this task.')
        return redirect('task_list')
    
    # Check if already submitted
    existing_submission = Submission.objects.filter(task=task, student=student_profile).first()
    if existing_submission:
        messages.warning(request, 'You have already submitted this task.')
        return redirect('submission_detail', pk=existing_submission.pk)
    
    # Check if deadline has passed
    if timezone.now() > task.deadline:
        messages.warning(request, 'The deadline for this task has passed, but you can still submit.')
    
    if request.method == 'POST':
        form = SubmissionForm(request.POST, request.FILES)
        if form.is_valid():
            submission = form.save(commit=False)
            submission.task = task
            submission.student = student_profile
            submission.save()
            messages.success(request, 'Submission uploaded successfully!')
            return redirect('submission_detail', pk=submission.pk)
    else:
        form = SubmissionForm()
    
    context = {
        'form': form,
        'task': task,
    }
    
    return render(request, 'submissions/submission_form.html', context)


@login_required
def edit_submission(request, pk):
    """Edit submission (student only, before evaluation)"""
    submission = get_object_or_404(Submission, pk=pk)
    
    if request.user.role != 'student' or submission.student.user != request.user:
        messages.error(request, 'Permission denied.')
        return redirect('submission_detail', pk=pk)
    
    if submission.status == 'evaluated':
        messages.error(request, 'Cannot edit an evaluated submission.')
        return redirect('submission_detail', pk=pk)
    
    if request.method == 'POST':
        form = SubmissionForm(request.POST, request.FILES, instance=submission)
        if form.is_valid():
            form.save()
            messages.success(request, 'Submission updated successfully!')
            return redirect('submission_detail', pk=pk)
    else:
        form = SubmissionForm(instance=submission)
    
    return render(request, 'submissions/submission_form.html', {'form': form, 'submission': submission})


@login_required
def evaluate_submission(request, pk):
    """Evaluate submission (company only)"""
    if request.user.role != 'company':
        messages.error(request, 'Only companies can evaluate submissions.')
        return redirect('submission_list')
    
    submission = get_object_or_404(Submission, pk=pk)
    
    # Check if user owns this internship
    if submission.task.internship.company != request.user.company_profile:
        messages.error(request, 'Permission denied.')
        return redirect('submission_detail', pk=pk)
    
    if request.method == 'POST':
        form = EvaluationForm(request.POST, instance=submission)
        if form.is_valid():
            evaluation = form.save(commit=False)
            evaluation.status = 'evaluated'
            evaluation.save()
            
            # Update student rating based on scores
            update_student_rating(submission.student)
            
            messages.success(request, 'Submission evaluated successfully!')
            
            # Check if all tasks are completed for certificate generation
            check_and_generate_certificate(request, submission.student, submission.task.internship)
            
            return redirect('submission_detail', pk=pk)
    else:
        form = EvaluationForm(instance=submission)
    
    context = {
        'form': form,
        'submission': submission,
    }
    
    return render(request, 'submissions/evaluation_form.html', context)


def update_student_rating(student_profile):
    """Update student's overall rating based on submission scores"""
    submissions = Submission.objects.filter(student=student_profile, status='evaluated', score__isnull=False)
    
    if submissions.exists():
        total_score = sum([s.score for s in submissions])
        total_max = sum([s.task.max_score for s in submissions])
        
        if total_max > 0:
            rating = (total_score / total_max) * 5  # Out of 5
            student_profile.rating = round(rating, 2)
            student_profile.save()


def check_and_generate_certificate(request, student_profile, internship):
    """Check if all tasks completed and generate certificate"""
    from certificates.models import Certificate
    from certificates.generator import generate_certificate_pdf
    
    # Get all tasks for this internship
    tasks = internship.tasks.all()
    
    # Check if student has completed all tasks
    completed_submissions = Submission.objects.filter(
        student=student_profile,
        task__internship=internship,
        status='evaluated'
    ).count()
    
    if completed_submissions == tasks.count() and tasks.count() > 0:
        # Check if certificate already exists
        if not Certificate.objects.filter(student=student_profile, internship=internship).exists():
            # Calculate average score
            submissions = Submission.objects.filter(
                student=student_profile,
                task__internship=internship,
                status='evaluated'
            )
            
            avg_score = sum([s.get_percentage() or 0 for s in submissions]) / submissions.count()
            
            # Create certificate
            certificate = Certificate.objects.create(
                student=student_profile,
                internship=internship,
                completion_score=round(avg_score, 2)
            )
            
            # Generate PDF
            generate_certificate_pdf(certificate)
            
            if request:
                messages.success(request, f'Certificate generated for {student_profile.full_name}!')
