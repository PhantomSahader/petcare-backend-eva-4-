from django.contrib import admin
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)

# REEMPLAZA 'tu_app' POR EL NOMBRE DE TU APLICACIÓN (ej: core, api, mascotas)
from core.views import MascotaViewSet

router = DefaultRouter()
router.register(r'mascotas', MascotaViewSet, basename='mascota')

urlpatterns = [
    path('admin/', admin.site.urls),
    
    # Endpoints de autenticación JWT
    path('api/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    
    # Rutas automáticas del CRUD (/api/mascotas/)
    path('api/', include(router.urls)),
]
