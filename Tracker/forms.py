from django import forms

class EmploymentForm(forms.Form):
    month = forms.CharField(max_length=100, required=True)
    company = forms.CharField(max_length=100, required=True)
    salary = forms.DecimalField(max_digits=10, decimal_places=2, required=True)
    profile = forms.CharField(max_length=100, required=True)
    google_location = forms.CharField(max_length=255, required=True)
    hr_name = forms.CharField(max_length=100, required=True)
    hr_contact_no = forms.CharField(max_length=15, required=True)