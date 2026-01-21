from django.db import models
from django.conf import settings

class Patient(models.Model):
    user=models.OneToOneField(settings.AUTH_USER_MODEL,on_delete=models.CASCADE,related_name='patient')
    name=models.CharField(max_length=50)
    age=models.PositiveIntegerField(null=True,blank=True)
    address=models.CharField(max_length=200,blank=True)
    GENDER_CHOICES=(
        ('male','male'),
        ('female','female'), 
        ('other','other'),
    )
    gender=models.CharField(max_length=10,choices=GENDER_CHOICES)



# Create your models here.
