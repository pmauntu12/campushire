from django.contrib.auth import get_user_model
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import Http404, HttpResponseRedirect
from django.urls import reverse_lazy
from django.utils.decorators import method_decorator
from django.views.generic import UpdateView, DetailView
from django.shortcuts import get_object_or_404
import os

from accounts.forms import StudentProfileUpdateForm
from accounts.models import User
from jobsapp.decorators import user_is_student
from jobsapp.models import Applicant, Job


class StudentDashboardView(DetailView):
    model = User
    template_name = 'jobs/student/dashboard.html'
    context_object_name = 'student'

    @method_decorator(login_required(login_url=reverse_lazy('accounts:login')))
    @method_decorator(user_is_student)
    def dispatch(self, request, *args, **kwargs):
        return super().dispatch(self.request, *args, **kwargs)

    def get_object(self, queryset=None):
        return self.request.user

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        user = self.request.user
        applicants = Applicant.objects.filter(user=user).select_related('job', 'job__user')
        
        # Separate applied jobs and confirmed jobs
        context['applied_jobs'] = applicants
        context['total_applied'] = applicants.count()
        context['confirmed_jobs'] = applicants.filter(confirmed=True)
        context['total_confirmed'] = applicants.filter(confirmed=True).count()
        
        return context


class EditProfileView(UpdateView):
    model = User
    form_class = StudentProfileUpdateForm
    context_object_name = 'student'
    template_name = 'jobs/student/edit-profile.html'
    success_url = reverse_lazy('jobs:student-dashboard')

    @method_decorator(login_required(login_url=reverse_lazy('accounts:login')))
    @method_decorator(user_is_student)
    def dispatch(self, request, *args, **kwargs):
        return super().dispatch(self.request, *args, **kwargs)

    def get(self, request, *args, **kwargs):
        try:
            self.object = self.get_object()
        except Http404:
            raise Http404("User doesn't exists")
        # context = self.get_context_data(object=self.object)
        return self.render_to_response(self.get_context_data())

    def get_object(self, queryset=None):
        obj = self.request.user
        print(obj)
        if obj is None:
            raise Http404("Job doesn't exists")
        return obj


class StudentProfileView(DetailView):
    model = get_user_model()
    template_name = 'jobs/student/profile.html'
    context_object_name = 'student'
    pk_url_kwarg = 'user_id'

    @method_decorator(login_required(login_url=reverse_lazy('accounts:login')))
    def dispatch(self, request, *args, **kwargs):
        return super().dispatch(self.request, *args, **kwargs)


@login_required(login_url=reverse_lazy('accounts:login'))
@user_is_student
def remove_student_profile_photo(request):
    """Remove student profile photo"""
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
    
    return HttpResponseRedirect(reverse_lazy('jobs:student-profile-edit'))
