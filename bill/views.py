from rest_framework import viewsets
from .models import Invoice, Payment
from .serializers import InvoiceSerializer, PaymentSerializer
from rest_framework.permissions import IsAuthenticated
from .permissions import IsAdminOrPatientBilling

class InvoiceViewSet(viewsets.ModelViewSet):
    queryset = Invoice.objects.all()
    serializer_class = InvoiceSerializer
    permission_classes = [IsAuthenticated, IsAdminOrPatientBilling]

class PaymentViewSet(viewsets.ModelViewSet):
    queryset = Payment.objects.all()
    serializer_class = PaymentSerializer
    permission_classes = [IsAuthenticated, IsAdminOrPatientBilling]

