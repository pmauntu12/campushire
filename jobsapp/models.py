from django.db import models
from django.utils import timezone

from accounts.models import User

JOB_TYPE = (
    ('1', "Full time"),
    ('2', "Part time"),
    ('3', "Internship"),
)

WORK_MODE = (
    ('remote', "Remote"),
    ('onsite', "On-site"),
    ('hybrid', "Hybrid"),
)

JOB_CATEGORY = (
    ('software-development', "Software Development"),
    ('web-development', "Web Development"),
    ('data-science', "Data Science & Analytics"),
    ('digital-marketing', "Digital Marketing"),
    ('graphic-design', "Graphic Design"),
    ('content-writing', "Content Writing"),
    ('research-assistant', "Research Assistant"),
    ('teaching-tutor', "Teaching/Tutoring"),
    ('business-development', "Business Development"),
    ('customer-service', "Customer Service"),
    ('data-entry', "Data Entry"),
    ('accounting', "Accounting & Finance"),
    ('hr', "Human Resources"),
    ('sales', "Sales & Marketing"),
    ('engineering', "Engineering"),
    ('other', "Other"),
)


class Job(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    title = models.CharField(max_length=300)
    description = models.TextField()
    location = models.CharField(max_length=150)
    type = models.CharField(choices=JOB_TYPE, max_length=10)
    work_mode = models.CharField(choices=WORK_MODE, max_length=10, default='onsite')
    category = models.CharField(choices=JOB_CATEGORY, max_length=100)
    last_date = models.DateTimeField()
    company_name = models.CharField(max_length=100)
    company_description = models.CharField(max_length=300)
    website = models.CharField(max_length=100, blank=True, default="")
    salary_min = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)
    salary_max = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)
    salary_negotiable = models.BooleanField(default=True)
    created_at = models.DateTimeField(default=timezone.now)
    filled = models.BooleanField(default=False)
    is_featured = models.BooleanField(default=False)
    is_trending = models.BooleanField(default=False)

    def __str__(self):
        return self.title


class Applicant(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    job = models.ForeignKey(Job, on_delete=models.CASCADE, related_name='applicants')
    created_at = models.DateTimeField(default=timezone.now)
    confirmed = models.BooleanField(default=False)

    def __str__(self):
        return self.user.get_full_name()