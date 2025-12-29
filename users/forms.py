from django import forms
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from .models import User

# Миксин для стилей (оставляем как был)
class StyleFormMixin:
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field_name, field in self.fields.items():
            field.widget.attrs.update({
                'class': 'w-full bg-flux-900 border border-gray-700 text-gray-200 text-sm rounded-lg focus:ring-flux-500 focus:border-flux-500 block p-2.5 placeholder-gray-500',
                'placeholder': field.label
            })

class UserRegisterForm(StyleFormMixin, UserCreationForm):
    class Meta:
        model = User
        fields = ['username', 'email']

class UserLoginForm(StyleFormMixin, AuthenticationForm):
    pass

class ProfileUpdateForm(StyleFormMixin, forms.ModelForm):
    class Meta:
        model = User
        fields = ['avatar', 'email', 'bio']