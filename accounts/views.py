from django.shortcuts import render, redirect
from django.views.generic import CreateView, TemplateView
from django.urls import reverse_lazy
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.utils.decorators import method_decorator

from .models import User
from .forms import PatientSignUpForm, DoctorSignUpForm
from .decorators import patient_required, doctor_required

class PatientSignUpView(CreateView):
    model = User
    form_class = PatientSignUpForm
    template_name = 'signup_form.html'

    def get_context_data(self, **kwargs):
        kwargs['user_type'] = 'Patient'
        return super().get_context_data(**kwargs)

    def form_valid(self, form):
        user = form.save()
        login(self.request, user)
        return redirect('patient_dashboard')

class DoctorSignUpView(CreateView):
    model = User
    form_class = DoctorSignUpForm
    template_name = 'signup_form.html'

    def get_context_data(self, **kwargs):
        kwargs['user_type'] = 'Doctor'
        return super().get_context_data(**kwargs)

    def form_valid(self, form):
        user = form.save()
        login(self.request, user)
        return redirect('doctor_dashboard')

class SignUpView(TemplateView):
    template_name = 'signup_choice.html'

@login_required
def login_success_redirect(request):
    if request.user.is_patient:
        return redirect('patient_dashboard')
    elif request.user.is_doctor:
        return redirect('doctor_dashboard')
    else:
        return redirect('login')

@method_decorator([login_required, patient_required], name='dispatch')
class PatientDashboardView(TemplateView):
    template_name = 'patient_dashboard.html'

@method_decorator([login_required, doctor_required], name='dispatch')
class DoctorDashboardView(TemplateView):
    template_name = 'doctor_dashboard.html'