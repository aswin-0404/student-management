from django.urls import path
from my_admin import views

urlpatterns = [
    path('admin_dashboard/',views.admin_dashboard,name='admin_dashboard'),
    path('student_list/',views.stud_list,name='student_list'),
    path('logout/',views.logout_view,name='logout'),
    path('add_stud/',views.add_student,name='add_stud'),
    path('admin_edit/<int:pk>/',views.admin_edit,name='admin_edit'),
    path('delete_conform/<int:pk>/',views.del_student,name='delete_conform')
]
