from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from .models import Appointment, MedicationPlan
from django.utils import timezone

class UserRegistrationForm(UserCreationForm):
    email = forms.EmailField(
        required=True,
        error_messages={
            'required': 'Email address is required.',
            'invalid': 'Please enter a valid email address.',
        }
    )

    class Meta:
        model = User
        fields = ('username', 'email')
        error_messages = {
            'username': {
                'required': 'Username is required.',
                'unique': 'This username is already taken.',
            }
        }

    def clean_email(self):
        email = self.cleaned_data.get('email')
        if User.objects.filter(email=email).exists():
            raise forms.ValidationError('An account with this email address already exists.')
        return email


class LoginForm(AuthenticationForm):
    username = forms.CharField(
        required=True,
        error_messages={'required': 'Please enter your username.'}
    )
    password = forms.CharField(
        widget=forms.PasswordInput,
        required=True,
        error_messages={'required': 'Please enter your password.'}
    )
    error_messages = {
        'invalid_login': 'Invalid username or password. Please try again.',
        'inactive': 'This account is inactive.',
    }


class AppointmentForm(forms.ModelForm):
    class Meta:
        model = Appointment
        fields = ['date', 'time', 'doctor_or_clinic', 'reason']
        widgets = {
            'date': forms.DateInput(attrs={'type': 'date'}),
            'time': forms.TimeInput(attrs={'type': 'time'}),
        }
        error_messages = {
            'date': {
                'required': 'Appointment date is required.',
                'invalid': 'Please enter a valid date.',
            },
            'time': {
                'required': 'Appointment time is required.',
                'invalid': 'Please enter a valid time.',
            },
            'doctor_or_clinic': {
                'required': 'Doctor or clinic name is required.',
            },
            'reason': {
                'required': 'Reason for the appointment is required.',
            },
        }
    def clean_date(self):
        date = self.cleaned_data.get('date')
        if date and date < timezone.localdate():
            if not (self.instance.pk and date == self.instance.date):
                raise forms.ValidationError('Appointment date cannot be in the past.')
        return date


class MedicationPlanForm(forms.ModelForm):
    class Meta:
        model = MedicationPlan
        fields = ['medication_name', 'instructions', 'planned_times']
        widgets = {
            'medication_name': forms.TextInput(attrs={'placeholder': 'e.g., Paracetamol 500mg'}),
            'instructions': forms.Textarea(attrs={'rows': 3, 'placeholder': 'e.g., Take 1 tablet twice daily after meals'}),
            'planned_times': forms.TextInput(attrs={'placeholder': 'e.g., 08:00, 20:00'}),
        }
        error_messages = {
            'medication_name': {
                'required': 'Medication name is required.',
            },
            'instructions': {
                'required': 'Usage instructions are required.',
            },
            'planned_times': {
                'required': 'Planned times are required.',
            },
        }