from celery import shared_task
from django.core.mail import send_mail
from .models import Appointment

@shared_task
def send_appointment_email(appointment_id):
    appointment = Appointment.objects.get(id=appointment_id)

    send_mail(
        subject="Appointment Confirmation",
        message=(
            f"Dear {appointment.patient.username},\n\n"
            f"Your appointment is confirmed.\n"
            f"Date: {appointment.date}\n"
            f"Time: {appointment.time}\n\n"
            f"Hospital Management System"
        ),
        from_email="iramlatif32@gmail.com",
        recipient_list=[appointment.patient.email],
        fail_silently=False,
    )
