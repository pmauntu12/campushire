from django.contrib.auth.models import AbstractUser
from django.db import models

from accounts.managers import UserManager

GENDER_CHOICES = (
    ('male', 'Male'),
    ('female', 'Female'))

YEAR_OF_STUDY_CHOICES = (
    ('1st', '1st Year'),
    ('2nd', '2nd Year'),
    ('3rd', '3rd Year'),
    ('4th', '4th Year'),
    ('masters', 'Masters'),
    ('phd', 'PhD'),
    ('graduate', 'Recent Graduate'),
)

EMPLOYER_TYPE_CHOICES = (
    ('individual', 'Individual'),
    ('organization', 'Organization'),
)


class User(AbstractUser):
    username = None
    role = models.CharField(max_length=12, error_messages={
        'required': "Role must be provided"
    })
    gender = models.CharField(max_length=10, blank=True, null=True, default="")
    year_of_study = models.CharField(max_length=20, blank=True, null=True, default="", choices=YEAR_OF_STUDY_CHOICES)
    email = models.EmailField(unique=True, blank=False,
                              error_messages={
                                  'unique': "A user with that email already exists.",
                              })
    phone_number = models.CharField(max_length=15, blank=True, null=True, default="")
    student_id = models.CharField(max_length=50, blank=True, null=True, default="")
    university = models.CharField(max_length=200, blank=True, null=True, default="")
    department = models.CharField(max_length=200, blank=True, null=True, default="")
    profile_photo = models.ImageField(upload_to='profile_photos/', blank=True, null=True)
    
    # Employer specific fields
    employer_type = models.CharField(max_length=20, blank=True, null=True, choices=EMPLOYER_TYPE_CHOICES)
    company_name = models.CharField(max_length=200, blank=True, null=True, default="")
    member_since = models.DateTimeField(auto_now_add=True, null=True, blank=True)
    description = models.TextField(blank=True, null=True, default="")  # Employer description
    
    # Student specific fields
    bio = models.TextField(blank=True, null=True, default="")  # Student bio

    USERNAME_FIELD = "email"
    REQUIRED_FIELDS = []

    def __unicode__(self):
        return self.email

    objects = UserManager()
