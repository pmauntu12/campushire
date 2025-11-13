from django.urls import path, include

from .views import *

app_name = "jobs"

urlpatterns = [
    path('', HomeView.as_view(), name='home'),
    path('search/', SearchView.as_view(), name='searh'),
    path('employer/dashboard/', include([
        path('', DashboardView.as_view(), name='employer-dashboard'),
        path('all-applicants/', ApplicantsListView.as_view(), name='employer-all-applicants'),
        path('applicants/<int:job_id>/', ApplicantPerJobView.as_view(), name='employer-dashboard-applicants'),
        path('mark-filled/<int:job_id>/', filled, name='job-mark-filled'),
    ])),
    path('apply-job/<int:job_id>/', ApplyJobView.as_view(), name='apply-job'),
    path('jobs/', JobListView.as_view(), name='jobs'),
    path('jobs/<int:id>/', JobDetailsView.as_view(), name='jobs-detail'),
    path('employer/jobs/create/', JobCreateView.as_view(), name='employer-jobs-create'),
    path('employer/jobs/edit/<int:job_id>/', JobUpdateView.as_view(), name='employer-jobs-edit'),
    path('employer/jobs/delete/<int:job_id>/', delete_job, name='employer-jobs-delete'),
    path('employer/applicant/confirm/<int:applicant_id>/', confirm_applicant, name='confirm-applicant'),
    path('student/dashboard/', StudentDashboardView.as_view(), name='student-dashboard'),
    path('student/profile/<int:user_id>/', StudentProfileView.as_view(), name='student-profile'),
    path('student/profile/edit/', EditProfileView.as_view(), name='student-profile-edit'),
    path('student/profile/remove-photo/', remove_student_profile_photo, name='student-remove-photo'),
    # Keep old URLs for backward compatibility
    path('employee/dashboard/', StudentDashboardView.as_view(), name='employee-dashboard'),
    path('employee/profile/<int:user_id>/', StudentProfileView.as_view(), name='employee-profile'),
    path('employee/profile/edit/', EditProfileView.as_view(), name='employee-profile-edit'),
    path('employee/profile/remove-photo/', remove_student_profile_photo, name='employee-remove-photo'),
    path('employer/profile/<int:user_id>/', EmployerProfileView.as_view(), name='employer-profile'),
    path('employer/profile/edit/', EditEmployerProfileView.as_view(), name='employer-profile-edit'),
    path('employer/profile/remove-photo/', remove_employer_profile_photo, name='employer-remove-photo'),
]
