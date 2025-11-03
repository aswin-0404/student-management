from django.db import models
from datetime import date
from django.contrib.auth.models import User

# Create your models here.

class Student(models.Model):
    user=models.OneToOneField(User,on_delete=models.CASCADE)
    roll_no=models.IntegerField()
    dep=models.CharField(max_length=100)
    year_of_admission=models.IntegerField(default=date.today().year)
    dob=models.DateField(null=True,blank=True)
    profile_pic=models.ImageField(upload_to='profilepics/',blank=True,null=True)

    def __str__(self):
        return f"{self.user.username}-{self.dep}"