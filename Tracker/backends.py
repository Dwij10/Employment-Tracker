from django.contrib.auth import backends
from .models import User

class EnrollmentNoBackend(backends.ModelBackend):
    def authenticate(self, request, enrollment_no=None, password=None, **kwargs):
        try:
            user = User.objects.get(enrollment_no=enrollment_no)
            if user.check_password(password):
                return user
        except User.DoesNotExist:
            return None