from django.contrib import admin
from .models import Submission


@admin.register(Submission)
class SubmissionAdmin(admin.ModelAdmin):
    list_display = ['student', 'task', 'submission_date', 'score', 'status']
    list_filter = ['status', 'submission_date']
    search_fields = ['student__full_name', 'task__title']
