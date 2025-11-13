from django import forms
from django.contrib.auth import authenticate
from django.contrib.auth.forms import UserCreationForm

from accounts.models import User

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


class EmployeeRegistrationForm(UserCreationForm):

    def __init__(self, *args, **kwargs):
        super(EmployeeRegistrationForm, self).__init__(*args, **kwargs)
        self.fields['year_of_study'].required = True
        self.fields['first_name'].label = "First Name"
        self.fields['last_name'].label = "Last Name"
        self.fields['password1'].label = "Password"
        self.fields['password2'].label = "Confirm Password"

        self.fields['first_name'].widget.attrs.update(
            {
                'placeholder': 'Enter First Name',
            }
        )
        self.fields['last_name'].widget.attrs.update(
            {
                'placeholder': 'Enter Last Name',
            }
        )
        self.fields['email'].widget.attrs.update(
            {
                'placeholder': 'Enter Email',
            }
        )
        self.fields['password1'].widget.attrs.update(
            {
                'placeholder': 'Enter Password',
            }
        )
        self.fields['password2'].widget.attrs.update(
            {
                'placeholder': 'Confirm Password',
            }
        )

    class Meta:
        model = User
        fields = ['first_name', 'last_name', 'email', 'password1', 'password2', 'year_of_study']
        error_messages = {
            'first_name': {
                'required': 'First name is required',
                'max_length': 'Name is too long'
            },
            'last_name': {
                'required': 'Last name is required',
                'max_length': 'Last Name is too long'
            },
            'year_of_study': {
                'required': 'Year of study is required'
            }
        }

    def clean_year_of_study(self):
        year_of_study = self.cleaned_data.get('year_of_study')
        if not year_of_study:
            raise forms.ValidationError("Year of study is required")
        return year_of_study

    def save(self, commit=True):
        user = super(UserCreationForm, self).save(commit=False)
        user.role = "employee"
        if commit:
            user.save()
        return user


EMPLOYER_TYPE_CHOICES = (
    ('individual', 'Individual'),
    ('organization', 'Organization'),
)


class EmployerRegistrationForm(UserCreationForm):
    employer_type = forms.ChoiceField(choices=EMPLOYER_TYPE_CHOICES, required=True, label="Employer Type")

    def __init__(self, *args, **kwargs):
        super(EmployerRegistrationForm, self).__init__(*args, **kwargs)
        self.fields['first_name'].label = "Employer/Business Name"
        self.fields['last_name'].label = "Address"
        self.fields['password1'].label = "Password"
        self.fields['password2'].label = "Confirm Password"
        self.fields['employer_type'].required = True

        self.fields['first_name'].widget.attrs.update(
            {
                'placeholder': 'Enter Employer or Business Name',
            }
        )
        self.fields['last_name'].widget.attrs.update(
            {
                'placeholder': 'Enter Address',
            }
        )
        self.fields['email'].widget.attrs.update(
            {
                'placeholder': 'Enter Email',
            }
        )
        self.fields['password1'].widget.attrs.update(
            {
                'placeholder': 'Enter Password',
            }
        )
        self.fields['password2'].widget.attrs.update(
            {
                'placeholder': 'Confirm Password',
            }
        )

    class Meta:
        model = User
        fields = ['first_name', 'last_name', 'email', 'employer_type', 'password1', 'password2']
        error_messages = {
            'first_name': {
                'required': 'Employer/Business name is required',
                'max_length': 'Name is too long'
            },
            'last_name': {
                'required': 'Address is required',
                'max_length': 'Address is too long'
            },
            'employer_type': {
                'required': 'Employer type is required'
            }
        }

    def save(self, commit=True):
        user = super(UserCreationForm, self).save(commit=False)
        user.role = "employer"
        user.employer_type = self.cleaned_data.get('employer_type')
        user.company_name = self.cleaned_data.get('first_name')
        if commit:
            user.save()
        return user


class UserLoginForm(forms.Form):
    email = forms.EmailField()
    password = forms.CharField(
        label="Password",
        strip=False,
        widget=forms.PasswordInput,
    )

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.user = None
        self.fields['email'].widget.attrs.update({'placeholder': 'Enter Email'})
        self.fields['password'].widget.attrs.update({'placeholder': 'Enter Password'})

    def clean(self, *args, **kwargs):
        email = self.cleaned_data.get("email")
        password = self.cleaned_data.get("password")

        if email and password:
            self.user = authenticate(email=email, password=password)

            if self.user is None:
                raise forms.ValidationError("User Does Not Exist.")
            if not self.user.check_password(password):
                raise forms.ValidationError("Password Does not Match.")
            if not self.user.is_active:
                raise forms.ValidationError("User is not Active.")

        return super(UserLoginForm, self).clean(*args, **kwargs)

    def get_user(self):
        return self.user


class EmployeeProfileUpdateForm(forms.ModelForm):

    def __init__(self, *args, **kwargs):
        super(EmployeeProfileUpdateForm, self).__init__(*args, **kwargs)
        self.fields['bio'].widget = forms.Textarea(attrs={'rows': 4})
        self.fields['first_name'].widget.attrs.update(
            {
                'placeholder': 'Enter First Name',
            }
        )
        self.fields['last_name'].widget.attrs.update(
            {
                'placeholder': 'Enter Last Name',
            }
        )
        self.fields['phone_number'].widget.attrs.update(
            {
                'placeholder': 'Enter Phone Number (e.g., +880 1XXX-XXXXXX)',
            }
        )
        self.fields['student_id'].widget.attrs.update(
            {
                'placeholder': 'Enter Student ID',
            }
        )
        self.fields['university'].widget.attrs.update(
            {
                'placeholder': 'Enter University Name',
            }
        )
        self.fields['department'].widget.attrs.update(
            {
                'placeholder': 'Enter Department',
            }
        )
        self.fields['bio'].widget.attrs.update(
            {
                'placeholder': 'Write a brief bio about yourself, your interests, and career goals...',
            }
        )

    class Meta:
        model = User
        fields = ["first_name", "last_name", "gender", "phone_number", "student_id", "university", "department", "bio", "profile_photo"]


# Alias for backward compatibility and clearer naming
StudentProfileUpdateForm = EmployeeProfileUpdateForm


class EmployerProfileUpdateForm(forms.ModelForm):

    def __init__(self, *args, **kwargs):
        super(EmployerProfileUpdateForm, self).__init__(*args, **kwargs)
        self.fields['first_name'].label = "Employer/Business Name"
        self.fields['last_name'].label = "Address"
        self.fields['employer_type'].label = "Employer Type"
        self.fields['description'].label = "About Your Company"
        self.fields['description'].widget = forms.Textarea(attrs={'rows': 4})
        self.fields['first_name'].widget.attrs.update(
            {
                'placeholder': 'Enter Employer or Business Name',
            }
        )
        self.fields['last_name'].widget.attrs.update(
            {
                'placeholder': 'Enter Address',
            }
        )
        self.fields['phone_number'].widget.attrs.update(
            {
                'placeholder': 'Enter Phone Number',
            }
        )
        self.fields['description'].widget.attrs.update(
            {
                'placeholder': 'Describe your company, mission, and values...',
            }
        )

    class Meta:
        model = User
        fields = ["first_name", "last_name", "employer_type", "phone_number", "description", "profile_photo"]
