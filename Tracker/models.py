from django.db import models
from django.contrib.auth.models import AbstractBaseUser, BaseUserManager, PermissionsMixin

class UserManager(BaseUserManager):
    def create_user(self, username=None, enrollment_no=None, password=None, **extra_fields):
        if not enrollment_no:
            raise ValueError("The Enrollment Number must be set")
        if not username:
            username = enrollment_no  # Default username to enrollment_no
        
        user = self.model(
            username=username,
            enrollment_no=enrollment_no,
            **extra_fields
        )
        user.set_password(password or 'abc@123')
        user.save(using=self._db)
        return user

    def create_superuser(self, username, password, **extra_fields):
        extra_fields.setdefault('is_staff', True)
        extra_fields.setdefault('is_superuser', True)
        return self.create_user(username, password=password, **extra_fields)

class User(AbstractBaseUser, PermissionsMixin):
    username = models.CharField(max_length=30, unique=True)
    enrollment_no = models.CharField(max_length=15, unique=True)
    full_name = models.CharField(max_length=100)
    is_active = models.BooleanField(default=True)
    is_staff = models.BooleanField(default=False)

    # Employment fields
    month = models.CharField(max_length=15, blank=True)
    company = models.CharField(max_length=100, blank=True)
    salary = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    profile = models.CharField(max_length=100, blank=True)
    google_location = models.CharField(max_length=200, blank=True)
    hr_name = models.CharField(max_length=100, blank=True)
    hr_contact_no = models.CharField(max_length=15, blank=True)

    USERNAME_FIELD = 'username'  # For admin login
    REQUIRED_FIELDS = ['enrollment_no', 'full_name']  # For createsuperuser command

    objects = UserManager()

    def __str__(self):
        return self.username