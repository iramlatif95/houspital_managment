from django.shortcuts import render

from rest_framework import viewsets
from .models import Medicine, Prescription
from .serializers import MedicineSerializer, PrescriptionSerializer
from rest_framework.permissions import IsAuthenticated
from .permissions import IsAdminDoctorPatient 

class MedicineViewSet(viewsets.ModelViewSet):
    queryset = Medicine.objects.all()
    serializer_class = MedicineSerializer
    permission_classes = [IsAuthenticated,IsAdminDoctorPatient]  



class PrescriptionViewSet(viewsets.ModelViewSet):
    queryset = Prescription.objects.all()
    serializer_class = PrescriptionSerializer
    permission_classes = [IsAuthenticated]

    def get_permissions(self):
        user = self.request.user
        if self.action in ['create', 'update', 'partial_update']:
            permission_classes = [IsAuthenticated, IsAdminDoctorPatient]
        else:
            permission_classes = [IsAuthenticated, IsAdminDoctorPatient]
        return [permission() for permission in permission_classes]
    
    def get_queryset(self):
        
        user = self.request.user
        if user.role == 'admin':
            return Prescription.objects.all()
        elif user.role == 'doctor':
            return Prescription.objects.filter(doctor__user=user)
        elif user.role == 'patient':
            return Prescription.objects.filter(patient__user=user)
        return Prescription.objects.none()


# Create your views here.
