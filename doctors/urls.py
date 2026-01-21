from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import DoctorViewSet
from rest_framework.urlpatterns import format_suffix_patterns


router = DefaultRouter()
router.register(r'', DoctorViewSet, basename='doctor')  

urlpatterns = [
    path('<str:version>/', include(router.urls)),  
]
urlpatterns = format_suffix_patterns(urlpatterns)
