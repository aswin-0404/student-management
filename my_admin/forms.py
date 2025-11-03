from student.models import Student
from django import forms 
from django.contrib.auth.models import User

class AdminStudent(forms.ModelForm):
    username=forms.CharField(max_length=50,required=True,label='Student username',widget=forms.TextInput(attrs={'autocomplete':'new-user'}))
    email=forms.EmailField(required=True,label='Student Email',widget=forms.EmailInput(attrs={'autocomplete':'new-email'}))
    password=forms.CharField(required=True,label='Student password', widget=forms.PasswordInput(attrs={'autocomplete':'new-password'}))

    class Meta:
        model=Student
        fields=['username','email','password','roll_no','dep','dob','year_of_admission']

        
class AdminUserEditForm(forms.ModelForm):
    class Meta:
        model=User
        fields=['username','email']

class AdminStudenteditform(forms.ModelForm):
    class Meta:
        model=Student
        fields=['roll_no','dep','dob','year_of_admission']