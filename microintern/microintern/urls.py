"""
Main URL configuration for microintern project.
"""
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from accounts import views as accounts_views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', accounts_views.landing, name='landing'),
    path('accounts/', include('accounts.urls')),
    path('internships/', include('internships.urls')),
    path('tasks/', include('tasks.urls')),
    path('submissions/', include('submissions.urls')),
    path('certificates/', include('certificates.urls')),
]

# Serve media files in development
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
