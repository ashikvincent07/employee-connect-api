from django.db import models

# id, title, dep, salary, location, exp, age, email, phone - Employee app

class Employee(models.Model):
    name = models.CharField(max_length=200)
    department = models.CharField(max_length=200)
    salary = models.PositiveIntegerField()
    location = models.CharField(max_length=200)
    experience = models.FloatField()
    age = models.PositiveIntegerField()
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=15, unique=True)


    