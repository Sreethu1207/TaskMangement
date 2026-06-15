from django.contrib.auth.forms import UserCreationForm
from django import forms

from TMApp.models import Login, UserRegistration, Task


class LoginRegistration(UserCreationForm):
    username = forms.CharField()
    email = forms.EmailField()
    password1 = forms.CharField(label='password', widget=forms.PasswordInput)
    password2 = forms.CharField(label='confirm password', widget=forms.PasswordInput)

    class Meta:
        model = Login
        fields = ('username', 'email', 'password1', 'password2')


class UserForm(forms.ModelForm):
    class Meta:
        model = UserRegistration
        fields = ('name', 'phone')


class TaskForm(forms.ModelForm):
    class Meta:
        model = Task
        fields = ('title', 'description')
