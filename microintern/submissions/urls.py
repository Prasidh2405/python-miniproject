from django.urls import path
from . import views

urlpatterns = [
    path('', views.submission_list, name='submission_list'),
    path('<int:pk>/', views.submission_detail, name='submission_detail'),
    path('task/<int:task_id>/submit/', views.create_submission, name='create_submission'),
    path('<int:pk>/edit/', views.edit_submission, name='edit_submission'),
    path('<int:pk>/evaluate/', views.evaluate_submission, name='evaluate_submission'),
]
