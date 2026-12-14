from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm


class UserRegistrationForm(UserCreationForm):
    email = forms.EmailField(
        required=True,
        error_messages={
            'required': 'E-posta adresi zorunludur.',
            'invalid': 'Lütfen geçerli bir e-posta adresi girin.',
        }
    )

    class Meta:
        model = User
        fields = ('username', 'email')
        error_messages = {
            'username': {
                'required': 'Kullanıcı adı zorunludur.',
                'unique': 'Bu kullanıcı adı zaten alınmış.',
            }
        }

    def clean_email(self):
        email = self.cleaned_data.get('email')
        if User.objects.filter(email=email).exists():
            raise forms.ValidationError('Bu e-posta adresi ile zaten kayıt olunmuş.')
        return email


class LoginForm(AuthenticationForm):
    username = forms.CharField(
        required=True,
        error_messages={'required': 'Lütfen kullanıcı adınızı girin.'}
    )
    password = forms.CharField(
        widget=forms.PasswordInput,
        required=True,
        error_messages={'required': 'Lütfen şifrenizi girin.'}
    )
    error_messages = {
        'invalid_login': 'Kullanıcı adı veya şifre hatalı. Lütfen tekrar deneyin.',
        'inactive': 'Bu hesap aktif değil.',
    }
    from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from .models import Appointment


class UserRegistrationForm(UserCreationForm):
    email = forms.EmailField(
        required=True,
        error_messages={
            'required': 'E-posta adresi zorunludur.',
            'invalid': 'Lütfen geçerli bir e-posta adresi girin.',
        }
    )

    class Meta:
        model = User
        fields = ('username', 'email')
        error_messages = {
            'username': {
                'required': 'Kullanıcı adı zorunludur.',
                'unique': 'Bu kullanıcı adı zaten alınmış.',
            }
        }

    def clean_email(self):
        email = self.cleaned_data.get('email')
        if User.objects.filter(email=email).exists():
            raise forms.ValidationError('Bu e-posta adresi ile zaten kayıt olunmuş.')
        return email


class LoginForm(AuthenticationForm):
    username = forms.CharField(
        required=True,
        error_messages={'required': 'Lütfen kullanıcı adınızı girin.'}
    )
    password = forms.CharField(
        widget=forms.PasswordInput,
        required=True,
        error_messages={'required': 'Lütfen şifrenizi girin.'}
    )
    error_messages = {
        'invalid_login': 'Kullanıcı adı veya şifre hatalı. Lütfen tekrar deneyin.',
        'inactive': 'Bu hesap aktif değil.',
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
                'required': 'Randevu tarihi zorunludur.',
                'invalid': 'Lütfen geçerli bir tarih girin.',
            },
            'time': {
                'required': 'Randevu saati zorunludur.',
                'invalid': 'Lütfen geçerli bir saat girin.',
            },
            'doctor_or_clinic': {
                'required': 'Doktor veya klinik adı zorunludur.',
            },
            'reason': {
                'required': 'Randevu nedeni zorunludur.',
            },
        }