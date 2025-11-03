from django.shortcuts import render,redirect,get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth import logout
from student.models import Student
from .forms import AdminStudent,AdminUserEditForm,AdminStudenteditform
from django.contrib import messages
from django.contrib.auth.models import User
from django.core.mail import send_mail
from django.conf import settings


# Create your views here.

@login_required
def admin_dashboard(request):
    return render(request,'admin_dashboard.html')  

def logout_view(request):
    logout(request)
    messages.success(request,"Logout Succesfully!")
    return redirect('login')

@login_required
def stud_list(request):
    query=request.GET.get('q')
    if query:
        student=Student.objects.filter(user__username__icontains=query)
    else:
        student=Student.objects.all()
    return render(request,'student_list.html',{'students':student})

def add_student(request):
    if request.method=='POST':
        form=AdminStudent(request.POST)
        if form.is_valid():
            username=form.cleaned_data['username']
            email=form.cleaned_data['email']
            password=form.cleaned_data['password']

            user=User.objects.create_user(username=username,email=email,password=password)
            
            student=form.save(commit=False)
            student.user=user
            student.save()

            send_mail(
                subject='Welcome to SmartLMS',
                message=f'Hi "{user.username}",Your account in SmartLMS created successfully!',
                from_email=settings.EMAIL_HOST_USER,
                recipient_list=[user.email],
                fail_silently=False,
            )
            messages.success(request,"Student Added Successfuly")
            return redirect('student_list')
    else:
        form=AdminStudent()
    return render(request,'stud_add.html',{'form':form})

def admin_edit(request,pk):
    student=get_object_or_404(Student,pk=pk)
    user=student.user
    if request.method=='POST':
        user_form=AdminUserEditForm(request.POST,instance=user)
        student_form=AdminStudenteditform(request.POST,instance=student)
        if user_form.is_valid() and student_form.is_valid:
            user_form.save()
            student_form.save() 
            return redirect('student_list')
    else:
        user_form=AdminUserEditForm(instance=user)
        student_form=AdminStudenteditform(instance=student)
    return render(request,'admin_edit.html',{
        'user_form':user_form,
        'student_form':student_form})

def del_student(request,pk):
    student=get_object_or_404(Student,pk=pk)
    if request.method=='POST':
        user=student.user
        student.delete()
        user.delete()
        return redirect('student_list')
    return render(request,'delete_conform.html',{'student':student})


            
