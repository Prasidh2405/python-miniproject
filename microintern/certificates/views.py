from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import FileResponse, HttpResponse
from .models import Certificate
from .generator import generate_certificate_pdf
import os


@login_required
def certificate_list(request):
    """List certificates for current user"""
    if request.user.role == 'student':
        certificates = Certificate.objects.filter(student=request.user.student_profile)
    elif request.user.role == 'company':
        certificates = Certificate.objects.filter(internship__company=request.user.company_profile)
    else:
        certificates = Certificate.objects.all()
    
    context = {
        'certificates': certificates,
    }
    
    return render(request, 'certificates/certificate_list.html', context)


@login_required
def certificate_detail(request, pk):
    """View certificate details"""
    certificate = get_object_or_404(Certificate, pk=pk)
    
    # Check permissions
    can_view = False
    if request.user.role == 'student' and certificate.student.user == request.user:
        can_view = True
    elif request.user.role == 'company' and certificate.internship.company == request.user.company_profile:
        can_view = True
    elif request.user.role == 'admin':
        can_view = True
    
    if not can_view:
        messages.error(request, 'Permission denied.')
        return redirect('certificate_list')
    
    context = {
        'certificate': certificate,
    }
    
    return render(request, 'certificates/certificate_detail.html', context)


@login_required
def download_certificate(request, pk):
    """Download certificate PDF"""
    certificate = get_object_or_404(Certificate, pk=pk)
    
    # Check permissions
    can_download = False
    if request.user.role == 'student' and certificate.student.user == request.user:
        can_download = True
    elif request.user.role == 'company' and certificate.internship.company == request.user.company_profile:
        can_download = True
    elif request.user.role == 'admin':
        can_download = True
    
    if not can_download:
        messages.error(request, 'Permission denied.')
        return redirect('certificate_list')
    
    # Generate PDF if it doesn't exist
    if not certificate.pdf_path:
        generate_certificate_pdf(certificate)
    
    # Serve PDF file
    if certificate.pdf_path and os.path.exists(certificate.pdf_path.path):
        response = FileResponse(open(certificate.pdf_path.path, 'rb'), content_type='application/pdf')
        response['Content-Disposition'] = f'attachment; filename="certificate_{certificate.certificate_id}.pdf"'
        return response
    else:
        messages.error(request, 'Certificate PDF not found.')
        return redirect('certificate_detail', pk=pk)


@login_required
def regenerate_certificate(request, pk):
    """Regenerate certificate PDF (admin/company only)"""
    certificate = get_object_or_404(Certificate, pk=pk)
    
    # Check permissions
    can_regenerate = False
    if request.user.role == 'company' and certificate.internship.company == request.user.company_profile:
        can_regenerate = True
    elif request.user.role == 'admin':
        can_regenerate = True
    
    if not can_regenerate:
        messages.error(request, 'Permission denied.')
        return redirect('certificate_detail', pk=pk)
    
    # Regenerate PDF
    generate_certificate_pdf(certificate)
    messages.success(request, 'Certificate regenerated successfully!')
    
    return redirect('certificate_detail', pk=pk)
