from django.shortcuts import render
from rest_framework import viewsets,filters
from.models import Patient   
from.serializers import PatientSerializer 
from .permissions import IsAdminorDoctorReadOnly 
from rest_framework.permissions import IsAuthenticated
from django_filters.rest_framework import DjangoFilterBackend 
from doctors.views import DoctorOnlyThrottle

class PatientViewSet(viewsets.ModelViewSet):
    queryset=Patient.objects.all()
    serializer_class=PatientSerializer 
    permission_classes=[IsAuthenticated, IsAdminorDoctorReadOnly]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter]
    throttle_classes = [DoctorOnlyThrottle]  

   
    filterset_fields = ['name']  

   
    search_fields = ['name']

    
    



# Create your views here.
