from django.contrib import admin
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from petcare.views import MascotaViewSet, CitaMedicaViewSet, registro_usuario, recuperar_password

router = DefaultRouter()
router.register(r'mascotas', MascotaViewSet)
router.register(r'citas', CitaMedicaViewSet)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('api/registro/', registro_usuario, name='registro'),
    path('api/recuperar-password/', recuperar_password, name='recuperar_password'),
    path('api/', include(router.urls)),
]
