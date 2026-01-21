from django.db import models
from doctors.models import Doctor
from patient.models import Patient

class Appointment(models.Model):
    patient=models.ForeignKey(Patient,on_delete=models.CASCADE,related_name='appointments')
    patient=models.ForeignKey(Doctor,on_delete=models.CASCADE,related_name='appointments')
    date_time=models.DateTimeField()
    STATUS_CHOICES=(
        ('pending','pending'),
        ('approved','approved'),
        ('rejected','rejected'),
    )
    status=models.CharField(max_length=10,choices=STATUS_CHOICES,default='pending')
    def __str__(self):
        return f"{self.patient.name},{self.doctor.name},{self.date_time}"



# Create your models here.
