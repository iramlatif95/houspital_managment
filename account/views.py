from django.shortcuts import render
from rest_framework import viewsets

from rest_framework.permissions import AllowAny
from .serializers import Registerserializer
from .models import User 



class RegisterViewSet(viewsets.ModelViewSet):
    queryset=User.objects.all()
    serializer_class=Registerserializer
    permission_classes=[AllowAny]
    http_method_names=['post']



# Create your views here.
