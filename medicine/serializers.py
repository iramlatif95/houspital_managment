from rest_framework import serializers
from .models import Medicine, Prescription, PrescriptionMedicine

class MedicineSerializer(serializers.ModelSerializer):
    class Meta:
        model = Medicine
        fields = '__all__'


class PrescriptionMedicineSerializer(serializers.ModelSerializer):
    medicine = MedicineSerializer(read_only=True)

    class Meta:
        model = PrescriptionMedicine
        fields = ['medicine', 'quantity']


class PrescriptionSerializer(serializers.ModelSerializer):
    medicines = PrescriptionMedicineSerializer(source='prescriptionmedicine_set', many=True, read_only=True)

    class Meta:
        model = Prescription
        fields = ['id', 'patient', 'doctor', 'appointment', 'notes', 'medicines', 'created_at']
