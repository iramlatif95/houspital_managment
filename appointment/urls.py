from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import AppointmentViewSet

router = DefaultRouter()
router.register('', AppointmentViewSet, basename='appointment')


urlpatterns = [
    path('<str:version>/', include(router.urls)),  
]

