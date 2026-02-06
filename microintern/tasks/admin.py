from django.contrib import admin
from .models import Task


@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    list_display = ['title', 'internship', 'deadline', 'max_score', 'created_at']
    list_filter = ['deadline', 'created_at']
    search_fields = ['title', 'internship__title']
