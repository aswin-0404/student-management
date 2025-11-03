from django.shortcuts import render,redirect,get_object_or_404
from django.contrib import messages
from django.contrib.auth.models import User
from django.contrib.auth import login,authenticate
from django.contrib.auth.decorators import login_required
from student.models import Student
from .forms import UserForm,StudentForm
from django.core.mail import send_mail
from django.conf import settings


# Create your views here.

def register(request):
    if request.method=='POST':
        username=request.POST.get('username')
        email=request.POST.get('email')
        password=request.POST.get('password')
        roll_no=request.POST.get('roll_no')
        dep=request.POST.get('dep')
        dob=request.POST.get('dob')

        if User.objects.filter(username=username).exists():
            messages.error(request,'Username already exists!')
            return redirect('register')
        
        user=User.objects.create_user(username=username,email=email,password=password)
        user.is_superuser=False
        user.is_staff=False
        user.save()

        Student.objects.create(
            user=user,
            roll_no=roll_no,
            dep=dep,
            dob=dob
            )
        
        send_mail(
            subject="SmartLMS Account created successfully!",
            message=f"Hi,{user.username} Your SmartLMS account created succesfully",
            from_email=settings.EMAIL_HOST_USER,
            recipient_list=[email],
            fail_silently=False
        )
        send_mail(
            subject="New student added!",
            message=f"New Student added!",
            from_email=settings.EMAIL_HOST_USER,
            recipient_list=['achu92706@gmail.com'],
            fail_silently=False
        )
        return redirect('login')
    return render(request,'register.html')

def user_login(request):
    if request.method=='POST':
        username=request.POST.get('username')
        password=request.POST.get('password')
        
        user=authenticate(request,username=username,password=password)

        if user is not None:
            login(request,user)

            if user.is_superuser:
                messages.success(request,f"Hi {user},Wlcome Back!")
                return redirect('admin_dashboard')
               
            else:
                messages.success(request,f"Welcome Back {user}!")
                return redirect('student_dashboard')           
        else:
            messages.error(request,'Invalid Username or Password')
            return redirect('login')
        
    return render(request,'login.html')

@login_required
def student_dashboard(request):
    return render(request,'student_dashboard.html')

@login_required
def student_profile(request):
    prof=get_object_or_404(Student,user=request.user)
    return render(request,'student_profile.html',{'stud':prof})

@login_required
def prof_edit(request):
    student=get_object_or_404(Student,user=request.user)

    if request.method=='POST':
        user_form=UserForm(request.POST, instance=request.user)
        student_form=StudentForm(request.POST,request.FILES,instance=student)

        if user_form.is_valid() and  student_form.is_valid():
            user_form.save()
            student_form.save()
            return redirect('student_profile')
        else:
            messages.error(request,'Please Correct the error part')
    else:
        user_form=UserForm(instance=request.user)
        student_form=StudentForm(instance=student)
    return render(request,'edit_profile.html',{
        'user_form':user_form,
        'student_form':student_form,
        'student':student,
    })