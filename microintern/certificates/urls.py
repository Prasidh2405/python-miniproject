from django.urls import path
from . import views

urlpatterns = [
    path('', views.certificate_list, name='certificate_list'),
    path('<int:pk>/', views.certificate_detail, name='certificate_detail'),
    path('<int:pk>/download/', views.download_certificate, name='download_certificate'),
    path('<int:pk>/regenerate/', views.regenerate_certificate, name='regenerate_certificate'),
]
