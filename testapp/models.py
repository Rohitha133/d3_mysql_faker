from django.db import models

class Student(models.Model):
    rollno=models.IntegerField()
    name=models.CharField(max_length=64)
    dob=models.DateField()
    marks=models.IntegerField()
    email=models.EmailField()
    phonenumber=models.BigIntegerField()
    address=models.TextField()