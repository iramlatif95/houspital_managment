from django.db import models
from django.contrib.auth.models import AbstractUser


class User(AbstractUser):
    ROLE_CHOICES=(
        ('admin','admin'),
        ('doctor','doctor'),
        ('patient','patient'),
)
    role=models.CharField(max_length=100,choices=ROLE_CHOICES,default='patient')

    

# Create your models here.
