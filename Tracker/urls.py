from django.urls import path
from . import views

app_name = 'tracker'  # Defines the namespace

urlpatterns = [
    path('', views.home, name='home'),
    path('login/', views.login, name='login'),
    path('logout/', views.logout, name='logout'),
    path('update-employment/', views.update_employment, name='update_employment'),
    path('change-password/', views.change_password, name='change_password'),
    path('view-csv/', views.view_csv, name='view_csv'),
]