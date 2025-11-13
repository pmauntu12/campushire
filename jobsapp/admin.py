from django.contrib import admin
from django.utils.html import format_html
from django.db.models import Count, Q
from django.urls import reverse
from django.utils.safestring import mark_safe
from django.utils import timezone
from datetime import timedelta
from jobsapp.models import Job, Applicant
from jobsapp.admin_site import admin_site


class ApplicantInline(admin.TabularInline):
    model = Applicant
    extra = 0
    readonly_fields = ('user', 'created_at', 'confirmed')
    can_delete = False
    fields = ('user', 'created_at', 'confirmed')


class JobAdmin(admin.ModelAdmin):
    list_display = ('title', 'employer_link', 'location', 'job_type_badge', 'work_mode_badge', 
                    'category', 'applicant_count', 'is_filled_badge', 'featured_badge', 'trending_badge', 
                    'created_at', 'last_date')
    list_filter = ('type', 'work_mode', 'category', 'filled', 'is_featured', 'is_trending', 'created_at', 'last_date')
    search_fields = ('title', 'company_name', 'location', 'description', 'user__email', 'user__first_name')
    ordering = ('-created_at',)
    date_hierarchy = 'created_at'
    
    fieldsets = (
        ('Job Information', {
            'fields': ('user', 'title', 'description', 'location', 'type', 'work_mode', 'category')
        }),
        ('Company Information', {
            'fields': ('company_name', 'company_description', 'website')
        }),
        ('Salary Information', {
            'fields': ('salary_min', 'salary_max', 'salary_negotiable')
        }),
        ('Status & Dates', {
            'fields': ('filled', 'is_featured', 'is_trending', 'last_date', 'created_at')
        }),
    )
    
    readonly_fields = ('created_at',)
    inlines = [ApplicantInline]
    
    actions = ['mark_as_filled', 'mark_as_open', 'mark_as_featured', 'unmark_as_featured', 
               'mark_as_trending', 'unmark_as_trending']
    
    def employer_link(self, obj):
        url = reverse('admin:accounts_user_change', args=[obj.user.id])
        return format_html('<a href="{}">{}</a>', url, obj.user.get_full_name() or obj.user.email)
    employer_link.short_description = 'Employer'
    
    def job_type_badge(self, obj):
        colors = {'1': '#28a745', '2': '#17a2b8', '3': '#ffc107'}
        labels = {'1': 'Full Time', '2': 'Part Time', '3': 'Internship'}
        return format_html(
            '<span style="background-color: {}; color: white; padding: 3px 10px; border-radius: 12px; font-size: 11px; font-weight: bold;">{}</span>',
            colors.get(obj.type, '#6c757d'),
            labels.get(obj.type, 'Unknown')
        )
    job_type_badge.short_description = 'Type'
    
    def work_mode_badge(self, obj):
        colors = {'remote': '#007bff', 'onsite': '#6c757d', 'hybrid': '#17a2b8'}
        return format_html(
            '<span style="background-color: {}; color: white; padding: 3px 10px; border-radius: 12px; font-size: 11px; font-weight: bold;">{}</span>',
            colors.get(obj.work_mode, '#6c757d'),
            obj.work_mode.title()
        )
    work_mode_badge.short_description = 'Work Mode'
    
    def applicant_count(self, obj):
        count = obj.applicants.count()
        return format_html('<span style="color: #243b71; font-weight: bold;">{}</span>', count)
    applicant_count.short_description = 'Applicants'
    
    def is_filled_badge(self, obj):
        if obj.filled:
            return format_html('<span style="color: red; font-weight: bold;">Filled</span>')
        return format_html('<span style="color: green; font-weight: bold;">Open</span>')
    is_filled_badge.short_description = 'Status'
    
    def featured_badge(self, obj):
        if obj.is_featured:
            return format_html('<span style="color: #edba57; font-weight: bold;">Featured</span>')
        return format_html('<span style="color: #ccc;">-</span>')
    featured_badge.short_description = 'Featured'
    
    def trending_badge(self, obj):
        if obj.is_trending:
            return format_html('<span style="color: #ff6b6b; font-weight: bold;">Trending</span>')
        return format_html('<span style="color: #ccc;">-</span>')
    trending_badge.short_description = 'Trending'
    
    def mark_as_filled(self, request, queryset):
        updated = queryset.update(filled=True)
        self.message_user(request, f'{updated} job(s) marked as filled.')
    mark_as_filled.short_description = 'Mark as Filled'
    
    def mark_as_open(self, request, queryset):
        updated = queryset.update(filled=False)
        self.message_user(request, f'{updated} job(s) marked as open.')
    mark_as_open.short_description = 'Mark as Open'
    
    def mark_as_featured(self, request, queryset):
        updated = queryset.update(is_featured=True)
        self.message_user(request, f'{updated} job(s) marked as featured.')
    mark_as_featured.short_description = 'Mark as Featured'
    
    def unmark_as_featured(self, request, queryset):
        updated = queryset.update(is_featured=False)
        self.message_user(request, f'{updated} job(s) removed from featured.')
    unmark_as_featured.short_description = 'Remove Featured'
    
    def mark_as_trending(self, request, queryset):
        updated = queryset.update(is_trending=True)
        self.message_user(request, f'{updated} job(s) marked as trending.')
    mark_as_trending.short_description = 'Mark as Trending'
    
    def unmark_as_trending(self, request, queryset):
        updated = queryset.update(is_trending=False)
        self.message_user(request, f'{updated} job(s) removed from trending.')
    unmark_as_trending.short_description = 'Remove Trending'
    
    def delete_selected_jobs(self, request, queryset):
        count = queryset.count()
        queryset.delete()
        self.message_user(request, f'{count} job(s) deleted successfully.')
    delete_selected_jobs.short_description = 'Delete selected jobs'


class ApplicantAdmin(admin.ModelAdmin):
    list_display = ('user_link', 'job_link', 'created_at', 'confirmed_badge', 'user_details')
    list_filter = ('confirmed', 'created_at', 'job__type', 'job__category')
    search_fields = ('user__email', 'user__first_name', 'user__last_name', 'job__title')
    ordering = ('-created_at',)
    date_hierarchy = 'created_at'
    
    readonly_fields = ('created_at',)
    
    actions = ['confirm_applicants', 'unconfirm_applicants', 'delete_applications']
    
    def user_link(self, obj):
        url = reverse('admin:accounts_user_change', args=[obj.user.id])
        return format_html('<a href="{}">{}</a>', url, obj.user.get_full_name() or obj.user.email)
    user_link.short_description = 'Applicant'
    
    def job_link(self, obj):
        url = reverse('admin:jobsapp_job_change', args=[obj.job.id])
        return format_html('<a href="{}">{}</a>', url, obj.job.title)
    job_link.short_description = 'Job'
    
    def confirmed_badge(self, obj):
        if obj.confirmed:
            return format_html('<span style="color: green; font-weight: bold;">✓ Confirmed</span>')
        return format_html('<span style="color: orange; font-weight: bold;">○ Pending</span>')
    confirmed_badge.short_description = 'Status'
    
    def user_details(self, obj):
        details = []
        if obj.user.university:
            details.append(f"🎓 {obj.user.university}")
        if obj.user.year_of_study:
            details.append(f"📅 {obj.user.get_year_of_study_display()}")
        return format_html('<small>{}</small>', ' | '.join(details) if details else '-')
    user_details.short_description = 'Details'
    
    def confirm_applicants(self, request, queryset):
        updated = queryset.update(confirmed=True)
        self.message_user(request, f'{updated} applicant(s) confirmed.')
    confirm_applicants.short_description = 'Confirm selected applicants'
    
    def unconfirm_applicants(self, request, queryset):
        updated = queryset.update(confirmed=False)
        self.message_user(request, f'{updated} applicant(s) unconfirmed.')
    unconfirm_applicants.short_description = 'Unconfirm selected applicants'
    
    def delete_applications(self, request, queryset):
        count = queryset.count()
        queryset.delete()
        self.message_user(request, f'{count} application(s) deleted successfully.')
    delete_applications.short_description = 'Delete selected applications'


# Register models with custom admin site
admin_site.register(Job, JobAdmin)
admin_site.register(Applicant, ApplicantAdmin)
