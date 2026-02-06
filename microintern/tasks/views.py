from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Task
from .forms import TaskForm
from internships.models import Internship, Application


@login_required
def task_list(request):
    """List tasks for current user"""
    if request.user.role == 'student':
        # Get tasks for internships student has applied to and been accepted
        student_profile = request.user.student_profile
        accepted_applications = Application.objects.filter(
            student=student_profile,
            status='accepted'
        ).values_list('internship_id', flat=True)
        
        tasks = Task.objects.filter(internship_id__in=accepted_applications)
    elif request.user.role == 'company':
        # Get tasks for company's internships
        company_profile = request.user.company_profile
        internships = company_profile.internships.values_list('id', flat=True)
        tasks = Task.objects.filter(internship_id__in=internships)
    else:
        tasks = Task.objects.none()
    
    context = {
        'tasks': tasks,
    }
    
    return render(request, 'tasks/task_list.html', context)


@login_required
def task_detail(request, pk):
    """View task details"""
    task = get_object_or_404(Task, pk=pk)
    
    # Check permissions
    can_view = False
    submission = None
    
    if request.user.role == 'company' and task.internship.company == request.user.company_profile:
        can_view = True
    elif request.user.role == 'student':
        # Check if student is accepted for this internship
        from submissions.models import Submission
        student_profile = request.user.student_profile
        application = Application.objects.filter(
            student=student_profile,
            internship=task.internship,
            status='accepted'
        ).first()
        
        if application:
            can_view = True
            # Get submission if exists
            submission = Submission.objects.filter(task=task, student=student_profile).first()
    
    if not can_view:
        messages.error(request, 'You do not have permission to view this task.')
        return redirect('task_list')
    
    context = {
        'task': task,
        'submission': submission,
    }
    
    return render(request, 'tasks/task_detail.html', context)


@login_required
def create_task(request, internship_id):
    """Create task for an internship (company only)"""
    if request.user.role != 'company':
        messages.error(request, 'Only companies can create tasks.')
        return redirect('task_list')
    
    internship = get_object_or_404(Internship, pk=internship_id)
    
    # Check if user owns this internship
    if internship.company != request.user.company_profile:
        messages.error(request, 'You do not have permission to create tasks for this internship.')
        return redirect('internship_detail', pk=internship_id)
    
    if request.method == 'POST':
        form = TaskForm(request.POST)
        if form.is_valid():
            task = form.save(commit=False)
            task.internship = internship
            task.save()
            messages.success(request, 'Task created successfully!')
            return redirect('task_detail', pk=task.pk)
    else:
        form = TaskForm()
    
    context = {
        'form': form,
        'internship': internship,
    }
    
    return render(request, 'tasks/task_form.html', context)


@login_required
def edit_task(request, pk):
    """Edit task (company only)"""
    task = get_object_or_404(Task, pk=pk)
    
    if request.user.role != 'company' or task.internship.company != request.user.company_profile:
        messages.error(request, 'Permission denied.')
        return redirect('task_detail', pk=pk)
    
    if request.method == 'POST':
        form = TaskForm(request.POST, instance=task)
        if form.is_valid():
            form.save()
            messages.success(request, 'Task updated successfully!')
            return redirect('task_detail', pk=pk)
    else:
        form = TaskForm(instance=task)
    
    return render(request, 'tasks/task_form.html', {'form': form, 'task': task})


@login_required
def delete_task(request, pk):
    """Delete task (company only)"""
    task = get_object_or_404(Task, pk=pk)
    
    if request.user.role != 'company' or task.internship.company != request.user.company_profile:
        messages.error(request, 'Permission denied.')
        return redirect('task_detail', pk=pk)
    
    if request.method == 'POST':
        internship_id = task.internship.id
        task.delete()
        messages.success(request, 'Task deleted successfully!')
        return redirect('internship_detail', pk=internship_id)
    
    return render(request, 'tasks/task_confirm_delete.html', {'task': task})
