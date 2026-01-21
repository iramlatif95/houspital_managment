from rest_framework import viewsets,filters
from rest_framework.permissions import IsAuthenticated
from .models import Doctor
from .serializers import DoctorSerializer
from .permissions import IsAdminOrDoctor 
from django_filters.rest_framework import DjangoFilterBackend 
from rest_framework.throttling import UserRateThrottle
from django.utils.decorators import method_decorator
from django.views.decorators.cache import cache_page
from rest_framework.renderers import JSONRenderer, BrowsableAPIRenderer

class DoctorOnlyThrottle(UserRateThrottle):
    scope = 'doctor_only' 



class DoctorViewSet(viewsets.ModelViewSet):
    queryset = Doctor.objects.all()
    serializer_class = DoctorSerializer
    permission_classes = [IsAuthenticated, IsAdminOrDoctor]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    throttle_classes = [DoctorOnlyThrottle]

   
    filterset_fields = ['name', 'field']  

   
    search_fields = ['name','field']

    ordering_fields = ['name'] 

    @method_decorator(cache_page(60*5))  # cache GET list
    def list(self, request, *args, **kwargs):
        return super().list(request, *args, **kwargs)

    @method_decorator(cache_page(60*5))  # cache GET retrieve
    def retrieve(self, request, *args, **kwargs):
        return super().retrieve(request, *args, **kwargs)
    
    renderer_classes = [JSONRenderer, BrowsableAPIRenderer]
    


# Create your views here.
