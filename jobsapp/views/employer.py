from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import HttpResponseRedirect
from django.urls import reverse_lazy
from django.utils.decorators import method_decorator
from django.views.generic import CreateView, ListView, UpdateView

from django.views.generic import DetailView
from django.shortcuts import get_object_or_404
import os

from accounts.forms import EmployerProfileUpdateForm
from accounts.models import User
from jobsapp.decorators import user_is_employer
from jobsapp.forms import CreateJobForm
from jobsapp.models import Job, Applicant


class EmployerProfileView(DetailView):
    model = User
    template_name = 'jobs/employer/profile.html'
    context_object_name = 'employer'
    pk_url_kwarg = 'user_id'

    def get_object(self, queryset=None):
        user_id = self.kwargs.get('user_id')
        user = get_object_or_404(User, id=user_id, role='employer')
        return user

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        employer = self.get_object()
        # Get jobs posted by this employer
        context['jobs'] = Job.objects.filter(user=employer).order_by('-created_at')
        return context


class EditEmployerProfileView(UpdateView):
    model = User
    form_class = EmployerProfileUpdateForm
    context_object_name = 'employer'
    template_name = 'jobs/employer/edit-profile.html'

    @method_decorator(login_required(login_url=reverse_lazy('accounts:login')))
    @method_decorator(user_is_employer)
    def dispatch(self, request, *args, **kwargs):
        return super().dispatch(self.request, *args, **kwargs)

    def get_object(self, queryset=None):
        return self.request.user
    
    def get_success_url(self):
        return reverse_lazy('jobs:employer-profile', kwargs={'user_id': self.request.user.id})


class DashboardView(ListView):
    model = Job
    template_name = 'jobs/employer/dashboard.html'
    context_object_name = 'jobs'

    @method_decorator(login_required(login_url=reverse_lazy('accounts:login')))
    @method_decorator(user_is_employer)
    def dispatch(self, request, *args, **kwargs):
        return super().dispatch(self.request, *args, **kwargs)

    def get_queryset(self):
        return self.model.objects.filter(user_id=self.request.user.id)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        jobs = self.get_queryset()
        
        # Calculate statistics
        context['total_jobs'] = jobs.count()
        context['active_jobs'] = jobs.filter(filled=False).count()
        
        # Calculate total applicants across all jobs
        total_applicants = 0
        for job in jobs:
            total_applicants += job.applicants.count()
        context['total_applicants'] = total_applicants
        
        return context


class ApplicantPerJobView(ListView):
    model = Applicant
    template_name = 'jobs/employer/applicants.html'
    context_object_name = 'applicants'
    paginate_by = 1

    @method_decorator(login_required(login_url=reverse_lazy('accounts:login')))
    @method_decorator(user_is_employer)
    def dispatch(self, request, *args, **kwargs):
        return super().dispatch(self.request, *args, **kwargs)

    def get_queryset(self):
        return Applicant.objects.filter(job_id=self.kwargs['job_id']).order_by('id')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['job'] = Job.objects.get(id=self.kwargs['job_id'])
        return context


class JobCreateView(CreateView):
    template_name = 'jobs/create.html'
    form_class = CreateJobForm
    extra_context = {
        'title': 'Post New Job'
    }
    success_url = reverse_lazy('jobs:employer-dashboard')

    @method_decorator(login_required(login_url=reverse_lazy('accounts:login')))
    @method_decorator(user_is_employer)
    def dispatch(self, request, *args, **kwargs):
        return super().dispatch(self.request, *args, **kwargs)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['employer'] = self.request.user
        return context

    def form_valid(self, form):
        form.instance.user = self.request.user
        return super(JobCreateView, self).form_valid(form)


class JobUpdateView(UpdateView):
    model = Job
    template_name = 'jobs/edit.html'
    form_class = CreateJobForm
    context_object_name = 'job'
    pk_url_kwarg = 'job_id'
    success_url = reverse_lazy('jobs:employer-dashboard')

    @method_decorator(login_required(login_url=reverse_lazy('accounts:login')))
    @method_decorator(user_is_employer)
    def dispatch(self, request, *args, **kwargs):
        return super().dispatch(self.request, *args, **kwargs)

    def get_queryset(self):
        return self.model.objects.filter(user_id=self.request.user.id)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = 'Edit Job'
        return context


class ApplicantsListView(ListView):
    model = Applicant
    template_name = 'jobs/employer/all-applicants.html'
    context_object_name = 'applicants'

    def get_queryset(self):
        # jobs = Job.objects.filter(user_id=self.request.user.id)
        return self.model.objects.filter(job__user_id=self.request.user.id)


@login_required(login_url=reverse_lazy('accounts:login'))
def filled(request, job_id=None):
    job = Job.objects.get(user_id=request.user.id, id=job_id)
    job.filled = True
    job.save()
    return HttpResponseRedirect(reverse_lazy('jobs:employer-dashboard'))


@login_required(login_url=reverse_lazy('accounts:login'))
def delete_job(request, job_id=None):
    job = Job.objects.get(user_id=request.user.id, id=job_id)
    job.delete()
    return HttpResponseRedirect(reverse_lazy('jobs:employer-dashboard'))


@login_required(login_url=reverse_lazy('accounts:login'))
def confirm_applicant(request, applicant_id=None):
    """Toggle confirmation status for an applicant"""
    applicant = Applicant.objects.get(id=applicant_id, job__user_id=request.user.id)
    applicant.confirmed = not applicant.confirmed
    applicant.save()
    return HttpResponseRedirect(request.META.get('HTTP_REFERER', reverse_lazy('jobs:employer-dashboard')))


@login_required(login_url=reverse_lazy('accounts:login'))
@user_is_employer
def remove_employer_profile_photo(request):
    """Remove employer profile photo"""
    if request.method == 'POST':
        user = request.user
        if user.profile_photo:
            # Delete the physical file
            try:
                if os.path.isfile(user.profile_photo.path):
                    os.remove(user.profile_photo.path)
            except Exception as e:
                pass
            # Clear the database field
            user.profile_photo = None
            user.save()
            messages.success(request, 'Profile photo removed successfully!')
        else:
            messages.info(request, 'No profile photo to remove.')
    
    return HttpResponseRedirect(reverse_lazy('jobs:employer-profile-edit'))
