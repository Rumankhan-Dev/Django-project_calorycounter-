from django import forms
from django.contrib.auth.models import AbstractUser
from .models import *


class RegisterForm(forms.ModelForm):
    password = forms.CharField(widget=forms.PasswordInput())
    confirm_password = forms.CharField(widget=forms.PasswordInput())

    class Meta:
        model = User
        fields = ['username', 'email', 'password']

    def clean(self):
        cleaned_data = super().clean()
        password = cleaned_data.get("password")
        confirm_password = cleaned_data.get("confirm_password")

        if password != confirm_password:
            raise forms.ValidationError("Password does not match")


class ProfileModelForm(forms.ModelForm):
    class Meta:
        model = ProfileModel
        fields = ['name', 'age', 'gender', 'height', 'weight']


class DailyCaloriesForm(forms.ModelForm):
    class Meta:
        model = DailyCalories
        fields = ['item_name', 'calorie_consumed']