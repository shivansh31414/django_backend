from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import User

class PatientSignUpForm(UserCreationForm):
    profile_picture = forms.ImageField(required=True)
    address_line1 = forms.CharField(required=True)
    city = forms.CharField(required=True)
    state = forms.CharField(required=True)
    pincode = forms.CharField(required=True)

    class Meta(UserCreationForm.Meta):
        model = User
        fields = ('username', 'first_name', 'last_name', 'email', 'profile_picture', 'address_line1', 'city', 'state', 'pincode')

    def save(self, commit=True):
        user = super().save(commit=False)
        user.is_patient = True
        if commit:
            user.save()
        return user

class DoctorSignUpForm(UserCreationForm):
    profile_picture = forms.ImageField(required=True)
    address_line1 = forms.CharField(required=True)
    city = forms.CharField(required=True)
    state = forms.CharField(required=True)
    pincode = forms.CharField(required=True)

    class Meta(UserCreationForm.Meta):
        model = User
        fields = ('username', 'first_name', 'last_name', 'email', 'profile_picture', 'address_line1', 'city', 'state', 'pincode')

    def save(self, commit=True):
        user = super().save(commit=False)
        user.is_doctor = True
        if commit:
            user.save()
        return user