from django.db import models
from django.core.validators  import RegexValidator
# Create your models here.

class Student(models.Model):
    stname=models.CharField(max_length=100)
    stage=models.IntegerField()
    stemail=models.EmailField()
    stphone=models.CharField(max_length=10,validators=[RegexValidator('[6-9]\d{9}')])