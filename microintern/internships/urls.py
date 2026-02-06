from django.urls import path
from . import views

urlpatterns = [
    path('', views.internship_list, name='internship_list'),
    path('<int:pk>/', views.internship_detail, name='internship_detail'),
    path('create/', views.create_internship, name='create_internship'),
    path('<int:pk>/edit/', views.edit_internship, name='edit_internship'),
    path('<int:pk>/delete/', views.delete_internship, name='delete_internship'),
    path('<int:pk>/apply/', views.apply_internship, name='apply_internship'),
    path('<int:pk>/applicants/', views.view_applicants, name='view_applicants'),
    path('application/<int:pk>/status/<str:status>/', views.update_application_status, name='update_application_status'),
]
