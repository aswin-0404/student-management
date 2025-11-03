from django import forms
from django.contrib.auth.models import User
from .models import Student

class UserForm(forms.ModelForm):
    class Meta:
        model=User
        fields=['username','email']

class StudentForm(forms.ModelForm):
    class Meta:
        model=Student
        fields=['roll_no','dep','year_of_admission','dob','profile_pic']