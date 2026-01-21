from rest_framework.permissions import BasePermission  

class IsAdminorDoctorReadOnly(BasePermission):

    def has_permission(self, request, view):
        return request.user.is_authenticated 
    
    def has_object_permission(self, request, view, obj):
        user=request.user  


        if user.role=='admin':
            return True  
        
        if user.role=='doctor' and request.method in['GET','HEAD','OPTIONS']:
            return True  
        
        if user.role=='patient' and obj.user==user:
            return True  
        
        return False
        
