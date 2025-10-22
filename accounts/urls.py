from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    path('', views.SignUpView.as_view(), name='signup_choice'),
    path('signup/patient/', views.PatientSignUpView.as_view(), name='patient_signup'),
    path('signup/doctor/', views.DoctorSignUpView.as_view(), name='doctor_signup'),

    path('login/', auth_views.LoginView.as_view(template_name='login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    path('login/redirect/', views.login_success_redirect, name='login_success_redirect'),

    path('dashboard/patient/', views.PatientDashboardView.as_view(), name='patient_dashboard'),
    path('dashboard/doctor/', views.DoctorDashboardView.as_view(), name='doctor_dashboard'),
]