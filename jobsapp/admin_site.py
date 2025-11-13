from django.contrib import admin
from django.utils import timezone
from datetime import timedelta


class CampusHireAdminSite(admin.AdminSite):
    site_header = "CampusHire Administration"
    site_title = "CampusHire Admin"
    index_title = "Welcome to CampusHire Admin Panel"
    index_template = 'admin/index.html'
    
    def each_context(self, request):
        context = super().each_context(request)
        
        # Add statistics to context
        from accounts.models import User
        from jobsapp.models import Job, Applicant
        
        context.update({
            'total_students': User.objects.filter(role='employee').count(),
            'total_employers': User.objects.filter(role='employer').count(),
            'total_jobs': Job.objects.count(),
            'total_applications': Applicant.objects.count(),
        })
        
        return context


# Create the custom admin site instance
admin_site = CampusHireAdminSite(name='admin')
