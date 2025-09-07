# Employment Tracker

A Django-based web application for tracking employment information of students/alumni. The application allows users to log in with their enrollment number, update their employment details, and manage their employment data through CSV exports.

## Features

- **User Authentication**: Custom authentication system using enrollment numbers
- **Employment Data Management**: Add, view, and track employment information
- **CSV Export/Download**: Export employment data to CSV format
- **Password Management**: Change password functionality
- **Dark/Light Mode**: Toggle between dark and light themes
- **Responsive Design**: Built with Tailwind CSS for mobile-friendly interface
- **Admin Panel**: Django admin interface for administrative tasks

## Technology Stack

- **Backend**: Django 5.2.4
- **Database**: SQLite3 (development)
- **Frontend**: HTML, CSS, JavaScript, Tailwind CSS
- **Authentication**: Custom authentication backend
- **File Storage**: CSV files for employment data export

## Installation

### Prerequisites
- Python 3.8 or higher
- pip (Python package installer)

### Setup Steps

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd Employement_Tracker
   ```

2. **Create a virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install required packages**
   ```bash
   pip install Django==5.2.4
   ```

4. **Apply database migrations**
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

5. **Create a superuser (optional)**
   ```bash
   python manage.py createsuperuser
   ```

6. **Collect static files**
   ```bash
   python manage.py collectstatic
   ```

7. **Run the development server**
   ```bash
   python manage.py runserver
   ```

8. **Access the application**
   - Visit `http://127.0.0.1:8000/` in your web browser
   - Admin panel: `http://127.0.0.1:8000/admin/`

## Project Structure

```
Employement_Tracker/
├── Employement_Tracker/        # Main project directory
│   ├── settings.py             # Django settings
│   ├── urls.py                 # Main URL configuration
│   ├── wsgi.py                 # WSGI configuration
│   └── asgi.py                 # ASGI configuration
├── Tracker/                    # Main application
│   ├── models.py               # Database models
│   ├── views.py                # View functions
│   ├── forms.py                # Django forms
│   ├── urls.py                 # App URL patterns
│   ├── admin.py                # Admin configuration
│   ├── backends.py             # Custom authentication backend
│   ├── migrations/             # Database migrations
│   └── templates/              # HTML templates
│       └── tracker/
│           ├── home.html       # Dashboard/home page
│           ├── login.html      # Login page
│           ├── update_employment.html
│           ├── change_password.html
│           └── views_csv.html
├── static/                     # Static files
│   ├── images/                 # Image assets
│   └── script.js              # JavaScript files
├── uploads/                    # CSV file storage
├── manage.py                   # Django management script
└── db.sqlite3                 # SQLite database
```

## Usage

### For Students/Alumni

1. **Login**: Use your enrollment number and password to log in
2. **Update Employment Info**: Fill out the employment form with:
   - Month of employment
   - Company name
   - Salary details
   - Job profile
   - Location
   - HR contact information
3. **View Data**: Access your employment history in a tabular format
4. **Download CSV**: Export your employment data as a CSV file
5. **Change Password**: Update your account password

### For Administrators

1. **Access Admin Panel**: Visit `/admin/` and log in with superuser credentials
2. **Manage Users**: Add, edit, or delete user accounts
3. **View Employment Data**: Access all employment records through the admin interface

## Models

### User Model
- **username**: Unique username (can be enrollment number)
- **enrollment_no**: Unique enrollment number
- **full_name**: Student's full name
- **Employment fields**: month, company, salary, profile, location, HR details

## Key Features Detail

### Custom Authentication
- Uses enrollment number as the primary authentication method
- Custom authentication backend (`EnrollmentNoBackend`)
- Fallback to Django's default ModelBackend

### CSV Export System
- Individual CSV files per user stored in `/uploads/` directory
- Automatic file creation and header management
- Download functionality with proper file response

### Dark Mode Toggle
- JavaScript-powered theme switching
- Persistent theme preference
- Tailwind CSS dark mode classes

## Configuration

### Important Settings
- `SECRET_KEY`: Change for production deployment
- `DEBUG`: Set to `False` for production
- `ALLOWED_HOSTS`: Configure for production domain
- `AUTH_USER_MODEL`: Points to custom User model
- `LOGIN_URL`: Custom login page URL

### File Upload Configuration
- CSV files stored in `uploads/` directory
- Automatic directory creation
- File naming pattern: `{enrollment_no}.csv`

## Development

### Running Tests
```bash
python manage.py test
```

### Creating Migrations
```bash
python manage.py makemigrations Tracker
python manage.py migrate
```

### Loading Initial Data
```bash
python manage.py loaddata datadump.json
```

## Security Considerations

- Change the `SECRET_KEY` before deployment
- Set `DEBUG = False` in production
- Configure proper `ALLOWED_HOSTS`
- Use HTTPS in production
- Implement proper file upload validation
- Regular security updates for Django

## Troubleshooting

### Common Issues

1. **Migration errors**: Run `python manage.py makemigrations` then `python manage.py migrate`
2. **Static files not loading**: Run `python manage.py collectstatic`
3. **Permission errors**: Ensure proper file permissions on uploads directory
4. **Login issues**: Check that enrollment numbers exist in the database

### Database Reset
```bash
# Delete database and migrations (development only)
del db.sqlite3
del Tracker/migrations/0*.py
python manage.py makemigrations Tracker
python manage.py migrate
python manage.py createsuperuser
```

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Write tests for new features
5. Submit a pull request

## License

This project is developed for educational purposes. Please check with the institution for specific licensing terms.

## Support

For issues and questions:
- Check the Django documentation: https://docs.djangoproject.com/
- Review the troubleshooting section above
- Contact the development team

## Changelog

### Version 1.0.0
- Initial release
- User authentication with enrollment numbers
- Employment data management
- CSV export functionality
- Dark mode support
- Responsive design with Tailwind CSS

---

**Note**: This application is designed for educational/institutional use for tracking student employment data. Ensure compliance with data privacy regulations when deploying in production.
