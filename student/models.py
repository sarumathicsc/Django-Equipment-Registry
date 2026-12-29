from django.db import models

class Student(models.Model):
    name = models.CharField(max_length=100)
    roll_number = models.IntegerField()
    department = models.CharField(max_length=100)
    email = models.EmailField()
    age = models.IntegerField()