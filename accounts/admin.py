from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from django.utils.html import format_html
from django.db.models import Count
from accounts.models import User
from jobsapp.admin_site import admin_site


class UserAdmin(BaseUserAdmin):
    list_display = ('email', 'get_full_name', 'role_display', 'is_active_badge', 'is_staff', 'date_joined', 'job_count')
    list_filter = ('role', 'is_active', 'is_staff', 'date_joined', 'employer_type', 'year_of_study')
    search_fields = ('email', 'first_name', 'last_name', 'company_name', 'university')
    ordering = ('-date_joined',)
    
    def role_display(self, obj):
        """Display role as Student or Employer"""
        if obj.role == 'employee':
            return format_html('<span style="color: #75b642; font-weight: 500;">Student</span>')
        elif obj.role == 'employer':
            return format_html('<span style="color: #edba57; font-weight: 500;">Employer</span>')
        return obj.role
    role_display.short_description = 'Role'
    
    fieldsets = (
        ('Account Information', {
            'fields': ('email', 'password')
        }),
        ('Personal Information', {
            'fields': ('first_name', 'last_name', 'gender', 'phone_number', 'profile_photo')
        }),
        ('Role & Status', {
            'fields': ('role', 'is_active', 'is_staff', 'is_superuser')
        }),
        ('Employee Specific', {
            'fields': ('student_id', 'university', 'department', 'year_of_study', 'bio'),
            'classes': ('collapse',)
        }),
        ('Employer Specific', {
            'fields': ('employer_type', 'company_name', 'description', 'member_since'),
            'classes': ('collapse',)
        }),
        ('Important Dates', {
            'fields': ('last_login', 'date_joined'),
            'classes': ('collapse',)
        }),
    )
    
    add_fieldsets = (
        (None, {
            'classes': ('wide',),
            'fields': ('email', 'first_name', 'last_name', 'role', 'password1', 'password2'),
        }),
    )
    
    readonly_fields = ('date_joined', 'last_login', 'member_since')
    
    actions = ['ban_users', 'activate_users', 'make_employer', 'make_employee']
    
    def get_full_name(self, obj):
        return obj.get_full_name() or obj.email
    get_full_name.short_description = 'Full Name'
    
    def is_active_badge(self, obj):
        if obj.is_active:
            return format_html('<span style="color: green; font-weight: bold;">✓ Active</span>')
        return format_html('<span style="color: red; font-weight: bold;">✗ Banned</span>')
    is_active_badge.short_description = 'Status'
    
    def job_count(self, obj):
        if obj.role == 'employer':
            count = obj.job_set.count()
            return format_html('<span style="color: #243b71; font-weight: bold;">{} jobs</span>', count)
        elif obj.role == 'employee':
            count = obj.applicant_set.count()
            return format_html('<span style="color: #75b642; font-weight: bold;">{} applications</span>', count)
        return '-'
    job_count.short_description = 'Activity'
    
    def ban_users(self, request, queryset):
        updated = queryset.update(is_active=False)
        self.message_user(request, f'{updated} user(s) have been banned.')
    ban_users.short_description = 'Ban selected users'
    
    def activate_users(self, request, queryset):
        updated = queryset.update(is_active=True)
        self.message_user(request, f'{updated} user(s) have been activated.')
    activate_users.short_description = 'Activate selected users'
    
    def make_employer(self, request, queryset):
        updated = queryset.update(role='employer')
        self.message_user(request, f'{updated} user(s) changed to employer role.')
    make_employer.short_description = 'Change to Employer'
    
    def make_employee(self, request, queryset):
        updated = queryset.update(role='employee')
        self.message_user(request, f'{updated} user(s) changed to employee role.')
    make_employee.short_description = 'Change to Employee'


# Register User model with custom admin site
admin_site.register(User, UserAdmin)
