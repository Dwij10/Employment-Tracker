from django.contrib.auth import authenticate, login as auth_login, logout as auth_logout
from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth.decorators import login_required
import os
from django.conf import settings
from .forms import EmploymentForm
from django.contrib.auth.forms import PasswordChangeForm
from django.contrib.auth import update_session_auth_hash
from django.http import HttpResponse, FileResponse
import csv

@login_required # login is required to access home view
def home(request):
    return render(request, 'tracker/home.html')

def login(request): #this handles login
    if request.method == 'POST':
        enrollment_no = request.POST.get('enrollment_no')
        password = request.POST.get('password')
        user = authenticate(request, enrollment_no=enrollment_no, password=password) 
        if user is not None:
            auth_login(request, user)
            next_url = request.POST.get('next', request.GET.get('next', 'tracker:home'))
            return redirect(next_url)
        else:
            messages.error(request, 'Invalid enrollment number or password.')
    return render(request, 'tracker/login.html')

def logout(request):
    auth_logout(request)
    return redirect('tracker:login')

@login_required
def update_employment(request): #updates employment details and write to csv
    if request.method == 'POST':
        form = EmploymentForm(request.POST)
        if form.is_valid():
            # Write form data to CSV
            user = request.user
            file_path = os.path.join(settings.BASE_DIR, 'Uploads', f"{user.enrollment_no}.csv")
            # Ensure the Uploads directory exists
            os.makedirs(os.path.dirname(file_path), exist_ok=True)
            # Define CSV headers
            headers = ['month', 'company', 'salary', 'profile', 'google_location', 'hr_name', 'hr_contact_no']
            # Get form data
            form_data = form.cleaned_data
            # Write to CSV (append mode to allow multiple entries)
            with open(file_path, mode='a', newline='') as file:
                writer = csv.writer(file)
                # Write headers if file is new/empty
                if os.path.getsize(file_path) == 0:
                    writer.writerow(headers)
                # Write form data as a row
                writer.writerow([
                    form_data['month'],
                    form_data['company'],
                    form_data['salary'],
                    form_data['profile'],
                    form_data['google_location'],
                    form_data['hr_name'],
                    form_data['hr_contact_no']
                ])
            messages.success(request, 'Employment details added to CSV.')
            return redirect('tracker:home')
    else:
        form = EmploymentForm()
    return render(request, 'tracker/update_employment.html', {'form': form})

@login_required 
def change_password(request): # change password view
    if request.method == 'POST':
        form = PasswordChangeForm(request.user, request.POST)
        if form.is_valid():
            user = form.save()
            update_session_auth_hash(request, user)
            messages.success(request, 'Password updated successfully.')
            return redirect('tracker:home')
    else:
        form = PasswordChangeForm(request.user)
    return render(request, 'tracker/change_password.html', {'form': form})

@login_required
def view_csv(request): # view csv file and download option 
    user = request.user
    file_path = os.path.join(settings.BASE_DIR, 'Uploads', f"{user.enrollment_no}.csv")

    if request.GET.get('download') == 'true' and os.path.exists(file_path):
        response = FileResponse(open(file_path, 'rb'), as_attachment=True, filename=f"{user.enrollment_no}.csv")
        return response

    headers = []
    rows = []
    if os.path.exists(file_path):
        with open(file_path, mode='r') as file:
            reader = csv.reader(file)
            headers = next(reader)
            for row in reader:
                rows.append(row)

    return render(request, 'tracker/views_csv.html', {
        'headers': headers,
        'rows': rows,
        'csv_exists': os.path.exists(file_path)
    })