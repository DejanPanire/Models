from django.db import models

# Create your models here.

class employee(models.Model):
    nombre = models.CharField(max_length=50)
    email=models.EmailField(max_length=30)
    fono= models.CharField(max_length=20)