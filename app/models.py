from django.db import models

# Create your models here.
class profile(models.Model):
    Name=models.CharField(max_length=200)
    Email=models.CharField(max_length=200)
    Phone=models.CharField(max_length=200)
    Summary=models.CharField(max_length=200)
    Degree=models.CharField(max_length=200)
    University=models.CharField(max_length=200)
    School=models.CharField(max_length=200)
    Previous_work=models.CharField(max_length=200)
    Skills=models.CharField(max_length=200)