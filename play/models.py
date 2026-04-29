

# Create your models here.
from django.db import models

class Course(models.Model):
    title=models.CharField(max_length=255)
    hour=models.IntegerField()
    phone=models.IntegerField(null=True)
    joined_date=models.CharField(null=True)
    

# Create your models here.
