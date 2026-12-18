from django import forms
from django.contrib.auth.forms import UserCreationForm,AuthenticationForm
from django.contrib.auth.models import User
from userprofile_app import models


class BootstrapFormMixin:
    """Apply Bootstrap 5 form-control styling to every form field."""

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            existing = field.widget.attrs.get('class', '')
            field.widget.attrs['class'] = f'{existing} form-control'.strip()


class UserRegistrationForm(BootstrapFormMixin, UserCreationForm):
    class Meta:
        model = User
        fields = ['username', 'first_name', 'last_name', 'email']


class UserProfileForm(BootstrapFormMixin, forms.ModelForm):
    class Meta:
        model = models.UserProfile
        fields = ['age', 'gender', 'adress', 'phone_no', 'dob']
        widgets = {
            'adress': forms.Textarea(attrs={'rows': 3}),
            'dob': forms.DateInput(attrs={'type': 'date'}),
        }

class UserLoginForm(BootstrapFormMixin, AuthenticationForm):
    pass