# CampusHire - Student Job Portal

![CampusHire Logo](static/img/campushire-logo.png)

**CampusHire** is a comprehensive web-based job portal designed specifically for university students and fresh graduates. It connects talented students with employers offering internships, part-time jobs, and entry-level career opportunities.

## 🎯 Project Overview

CampusHire bridges the gap between academic institutions and the job market by providing a dedicated platform where:
- **Students** can create profiles, browse job listings, and apply for opportunities tailored to their academic background
- **Employers** can post job openings, manage applications, and discover talented students and fresh graduates

## ✨ Features

### For Students
- **📝 Profile Management**: Create and customize your student profile with academic information
  - University, department, and student ID
  - Year of study (1st-4th year, Masters, PhD, Recent Graduate)
  - Profile photo upload and management
  - Bio and personal information
- **🔍 Job Search**: Browse and filter job listings by:
  - Job type (Full-time, Part-time, Internship)
  - Work mode (Remote, On-site, Hybrid)
  - Category (16+ categories including Software Development, Data Science, Marketing, etc.)
  - Location
- **📋 Application Management**: Apply to jobs and track application status
- **💼 Dashboard**: View applied jobs and manage your profile

### For Employers
- **🏢 Company Profile**: Create employer profiles with company information
  - Company name and description
  - Profile photo/logo upload
  - Employer type (Individual or Organization)
- **➕ Job Posting**: Post detailed job listings with:
  - Job title, description, and requirements
  - Salary range (negotiable or fixed)
  - Application deadline
  - Work mode and location
  - Job categorization
- **👥 Applicant Management**: View and manage job applications
  - Review student profiles
  - Confirm/shortlist applicants
  - Track all applicants across multiple job postings
- **📊 Dashboard**: Overview of posted jobs and received applications

### General Features
- **🔐 Secure Authentication**: Email-based registration and login system
- **🎨 Responsive Design**: Mobile-friendly interface using Bootstrap
- **🔔 Notifications**: Real-time feedback with success/error messages
- **🏷️ Featured & Trending Jobs**: Highlight important job postings
- **📄 Static Pages**: About Us, Contact, Terms & Conditions

## 🛠️ Technology Stack

### Backend
- **Framework**: Django 4.2.16
- **Language**: Python 3.x
- **Database**: SQLite (Development) / PostgreSQL (Production ready)
- **Authentication**: Django's built-in authentication with custom User model

### Frontend
- **HTML5** & **CSS3**
- **Bootstrap 4**: Responsive design framework
- **JavaScript**: Enhanced user interactions
- **Font Awesome 4.7.0**: Icon library
- **Owl Carousel**: Image/content carousels

### Additional Libraries
- **django-widget-tweaks**: Form rendering customization
- **Pillow**: Image processing for profile photos
- **WhiteNoise**: Static file serving
- **Gunicorn**: WSGI HTTP Server (Production)

## 📋 Prerequisites

- Python 3.8 or higher
- pip (Python package installer)
- Virtual environment (recommended)

## 🚀 Installation

### 1. Clone the Repository
```bash
git clone https://github.com/pmauntu12/campushire
cd campushire
```

### 2. Create Virtual Environment
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Configure Settings
Update `jobs/settings.py` if needed:
- Change `SECRET_KEY` for production
- Set `DEBUG = False` in production
- Configure `ALLOWED_HOSTS`
- Update database settings for production

### 5. Run Migrations
```bash
python manage.py migrate
```

### 6. Create Superuser (Admin)
```bash
python manage.py createsuperuser
```

### 7. Collect Static Files (Production)
```bash
python manage.py collectstatic
```

### 8. Run Development Server
```bash
python manage.py runserver
```

Visit `http://127.0.0.1:8000/` in your browser.

## 📁 Project Structure

```
campushire/
├── accounts/               # User authentication & profiles
│   ├── forms.py           # Registration and profile forms
│   ├── models.py          # Custom User model
│   ├── views.py           # Authentication views
│   └── urls.py            # Account-related URLs
├── jobsapp/               # Job posting & applications
│   ├── models.py          # Job and Applicant models
│   ├── forms.py           # Job creation forms
│   ├── admin.py           # Admin customization
│   ├── decorators.py      # Role-based access decorators
│   ├── urls.py            # Job-related URLs
│   └── views/
│       ├── home.py        # Homepage views
│       ├── student.py     # Student-specific views
│       └── employer.py    # Employer-specific views
├── jobs/                  # Project settings
│   ├── settings.py        # Django configuration
│   ├── urls.py            # Main URL configuration
│   └── wsgi.py            # WSGI configuration
├── templates/             # HTML templates
│   ├── base.html          # Base template
│   ├── home.html          # Homepage
│   ├── accounts/          # Auth templates
│   │   ├── login.html
│   │   ├── student/
│   │   └── employer/
│   └── jobs/              # Job templates
│       ├── jobs.html
│       ├── details.html
│       ├── student/
│       └── employer/
├── static/                # Static files (CSS, JS, images)
│   ├── css/
│   ├── js/
│   ├── img/
│   └── vendor/            # Third-party libraries
├── media/                 # User-uploaded files
│   └── profile_photos/
├── manage.py              # Django management script
├── requirements.txt       # Python dependencies
├── Procfile              # Heroku deployment config
└── README.md             # This file
```

## 🎨 User Roles

The platform supports two distinct user roles:

### Student (role: 'employee')
- Can create and manage profile
- Browse and search job listings
- Apply to jobs
- View application history

### Employer (role: 'employer')
- Can create company profile
- Post and manage job listings
- View applicants
- Shortlist candidates

## 🔑 Key Models

### User Model
Custom user model with role-based authentication:
- Email as username
- Role field (employee/employer)
- Profile photo support
- Academic information (students)
- Company information (employers)

### Job Model
- Job details (title, description, location)
- Employment type (Full-time, Part-time, Internship)
- Work mode (Remote, On-site, Hybrid)
- Salary range
- Application deadline
- Featured/Trending flags

### Applicant Model
- Links students to jobs they've applied for
- Application timestamp
- Confirmation status

## 🔒 Security Features

- CSRF protection enabled
- Secure password hashing
- Role-based access control with custom decorators
- Login required for sensitive operations
- XSS protection through Django templates

## 🎨 Customization

### Color Scheme
The platform uses a distinctive color palette:
- **Primary Dark Blue**: #243b71
- **Primary Green**: #75b642
- **Primary Gold**: #edba57

To customize, update the CSS variables in `templates/base.html` or `static/css/custom.css`.

### Logo
Replace `static/img/campushire-logo.png` with your own logo.


## 📊 Admin Panel

Access the admin panel at `/admin/` with superuser credentials:

Features:
- User management (Students & Employers)
- Job posting moderation
- Application tracking
- Custom dashboard with statistics
- Bulk actions support

## 🤝 Contributing

Contributions are welcome! Please follow these steps:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 👥 Authors

- **Development Team** - Initial work and ongoing development

## 🙏 Acknowledgments

- Bootstrap team for the responsive framework
- Django community for excellent documentation
- Font Awesome for icon library
- All contributors who have helped improve the platform

## 📞 Support

For support, please contact:
- Email: support@campushire.com
- Visit: Contact page on the website

## 🔄 Version History

- **v1.0.0** - Initial release
  - Student and employer registration
  - Job posting and application system
  - Profile management

---

**CampusHire** - Empowering Student Careers 🎓💼
