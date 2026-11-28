from rest_framework import viewsets, permissions
from .models import Mascota
from .serializers import MascotaSerializer

class IsAdminOrOwner(permissions.BasePermission):
    """Permiso personalizado: los doctores/staff tienen acceso total, los clientes solo a sus recursos."""
    def has_object_permission(self, request, view, obj):
        if request.user.is_staff:
            return True
        return obj.propietario == request.user

class MascotaViewSet(viewsets.ModelViewSet):
    queryset = Mascota.objects.all()
    serializer_class = MascotaSerializer
    permission_classes = [permissions.IsAuthenticated, IsAdminOrOwner]

    def get_queryset(self):
        user = self.request.user
        if user.is_staff:
            return Mascota.objects.all()
        return Mascota.objects.filter(propietario=user)

    def perform_create(self, serializer):
        user = self.request.user
        if user.is_staff:
            serializer.save()
        else:
            serializer.save(propietario=user)
