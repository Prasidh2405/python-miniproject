from django.contrib import admin
from .models import Certificate


@admin.register(Certificate)
class CertificateAdmin(admin.ModelAdmin):
    list_display = ['certificate_id', 'student', 'internship', 'issue_date', 'completion_score']
    list_filter = ['issue_date']
    search_fields = ['certificate_id', 'student__full_name', 'internship__title']
    readonly_fields = ['certificate_id', 'issue_date']
