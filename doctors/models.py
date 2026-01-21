from django.db import models
from django.conf import settings

class Doctor(models.Model):
    user=models.OneToOneField(settings.AUTH_USER_MODEL,on_delete=models.CASCADE,related_name='doctor')
    name=models.CharField(max_length=50)
    field=models.CharField(max_length=100)
    qualification=models.CharField(max_length=300)
    salary=models.DecimalField(max_digits=10,decimal_places=2)
    GENDER_CHOICES=(
        ('male','male'),
        ('female','female'),
        ('other','other')
    )
    gender=models.CharField(max_length=10,choices=GENDER_CHOICES)
    experience=models.IntegerField()

    def __str__(self):
        return f"{self.name},({self.field})"

# Create your models here.
