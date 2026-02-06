from django.urls import path
from . import views

urlpatterns = [
    path('register/', views.register, name='register'),
    path('login/', views.user_login, name='login'),
    path('logout/', views.user_logout, name='logout'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('profile/student/create/', views.create_student_profile, name='create_student_profile'),
    path('profile/student/edit/', views.edit_student_profile, name='edit_student_profile'),
    path('profile/company/create/', views.create_company_profile, name='create_company_profile'),
    path('profile/company/edit/', views.edit_company_profile, name='edit_company_profile'),
]
