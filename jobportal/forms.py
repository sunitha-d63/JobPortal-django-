from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import User, Job, Applicant

class RegisterForm(UserCreationForm):
    role = forms.ChoiceField(
        choices=User.ROLE_CHOICES, 
        widget=forms.Select(attrs={'class': 'form-select'})
    )
    class Meta:
        model = User
        fields = ['username', 'email', 'role', 'password1', 'password2']

class JobForm(forms.ModelForm):
    class Meta:
        model = Job
        fields = ['title', 'description', 'location', 'salary', 'is_active']

class ApplicantForm(forms.ModelForm):
    class Meta:
        model = Applicant
        fields = ['resume']
