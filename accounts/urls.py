from django.urls import path, include

from django.conf import settings
from django.conf.urls.static import static

from .views import *

app_name = "accounts"

urlpatterns = [
    path('student/register/', RegisterStudentView.as_view(), name='student-register'),
    path('employee/register/', RegisterStudentView.as_view(), name='employee-register'),  # Keep for backward compatibility
    path('employer/register/', RegisterEmployerView.as_view(), name='employer-register'),
    path('logout/', LogoutView.as_view(), name='logout'),
    path('login/', LoginView.as_view(), name='login'),
    path('about/', AboutView.as_view(), name='about'),
    path('contact/', ContactView.as_view(), name='contact'),
    path('terms/', TermsView.as_view(), name='terms'),
]+static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
