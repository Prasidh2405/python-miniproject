from django.contrib import admin
from .models import Internship, Application


@admin.register(Internship)
class InternshipAdmin(admin.ModelAdmin):
    list_display = ['title', 'company', 'duration', 'is_paid', 'is_active', 'posted_date']
    list_filter = ['is_active', 'is_paid', 'posted_date']
    search_fields = ['title', 'company__company_name']


@admin.register(Application)
class ApplicationAdmin(admin.ModelAdmin):
    list_display = ['student', 'internship', 'status', 'match_score', 'applied_date']
    list_filter = ['status', 'applied_date']
    search_fields = ['student__full_name', 'internship__title']
