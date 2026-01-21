from rest_framework.permissions import BasePermission, SAFE_METHODS

class IsAdminOrPatientBilling(BasePermission):
    
    def has_permission(self, request, view):
        return request.user.is_authenticated

    def has_object_permission(self, request, view, obj):
        user = request.user

        # Admin can do anything
        if user.role == 'admin':
            return True


        if user.role == 'patient' and request.method in SAFE_METHODS:
            return obj.patient.user == user  

        return False
