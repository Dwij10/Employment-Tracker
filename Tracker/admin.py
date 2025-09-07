from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from .models import User

class UserAdmin(BaseUserAdmin):
    list_display = ['enrollment_no', 'full_name']
    fieldsets = (
        (None, {'fields': ('enrollment_no', 'password')}),
        ('Personal info', {'fields': ('full_name',)}),
        ('Employment', {'fields': ('month', 'company', 'salary', 'profile', 'google_location', 'hr_name', 'hr_contact_no')}),
        ('Permissions', {'fields': ('is_active', 'is_staff', 'is_superuser')}),
    )
    add_fieldsets = (
        (None, {
            'classes': ('wide',),
            'fields': ('enrollment_no', 'full_name', 'password1', 'password2'),
        }),
    )
    search_fields = ('enrollment_no',)
    ordering = ('enrollment_no',)

admin.site.register(User, UserAdmin)
