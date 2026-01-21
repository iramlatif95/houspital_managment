from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import MedicineViewSet, PrescriptionViewSet


router = DefaultRouter()
router.register('medicines', MedicineViewSet, basename='medicines')
router.register('prescriptions', PrescriptionViewSet, basename='prescriptions')


urlpatterns = [
    path('<str:version>/', include(router.urls)),  
]
