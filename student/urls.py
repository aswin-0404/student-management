from django.urls import path
from . import views


urlpatterns = [
    path('register/',views.register,name='register'),
    path('',views.user_login,name='login'),
    path('student_dashboard/',views.student_dashboard,name='student_dashboard'),
    path('student_profile/',views.student_profile,name='student_profile'),
    path('edit_profile/',views.prof_edit,name='edit_profile')
]
