from django.contrib import admin
from .models import User, StudentProfile, CompanyProfile


@admin.register(User)
class UserAdmin(admin.ModelAdmin):
    list_display = ['username', 'email', 'role', 'is_active']
    list_filter = ['role', 'is_active']
    search_fields = ['username', 'email']


@admin.register(StudentProfile)
class StudentProfileAdmin(admin.ModelAdmin):
    list_display = ['full_name', 'user', 'rating', 'created_at']
    search_fields = ['full_name', 'user__username']
    list_filter = ['rating']


@admin.register(CompanyProfile)
class CompanyProfileAdmin(admin.ModelAdmin):
    list_display = ['company_name', 'domain', 'verified', 'created_at']
    search_fields = ['company_name', 'domain']
    list_filter = ['verified', 'domain']
