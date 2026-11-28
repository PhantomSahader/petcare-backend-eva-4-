from rest_framework.permissions import AllowAny
from rest_framework.decorators import permission_classes
import boto3
from rest_framework import viewsets, permissions, status
from rest_framework.response import Response
from rest_framework.decorators import api_view
from django.contrib.auth.models import User
from .models import Mascota, CitaMedica
from .serializers import MascotaSerializer, CitaMedicaSerializer

class EsVeterinarioOSoloLectura(permissions.BasePermission):
    def has_permission(self, request, view):
        if not request.user or not request.user.is_authenticated:
            return False
        if request.method in permissions.SAFE_METHODS:
            return True
        return bool(request.user.is_staff)

class MascotaViewSet(viewsets.ModelViewSet):
    queryset = Mascota.objects.all()
    serializer_class = MascotaSerializer
    permission_classes = [EsVeterinarioOSoloLectura]

    def perform_create(self, serializer):
        mascota = serializer.save(propietario=self.request.user)
        try:
            sns = boto3.client('sns', region_name='us-east-1')
            topics = sns.list_topics()
            topic_arn = next((t['TopicArn'] for t in topics.get('Topics', []) if 'petcare-alertas-topic' in t['TopicArn']), None)
            if topic_arn:
                mensaje = f"¡Alerta PetCare! Se ha registrado una nueva mascota:\n\n- Nombre: {mascota.nombre}\n- Especie: {mascota.especie}\n- Propietario: {self.request.user.username}"
                sns.publish(TopicArn=topic_arn, Message=mensaje, Subject='Nueva Mascota Registrada - PetCare')
        except Exception as e:
            print(f"Error al enviar notificación SNS: {e}")

class CitaMedicaViewSet(viewsets.ModelViewSet):
    queryset = CitaMedica.objects.all()
    serializer_class = CitaMedicaSerializer
    permission_classes = [EsVeterinarioOSoloLectura]

@api_view(['POST'])
@permission_classes([AllowAny])
def registro_usuario(request):
    username = request.data.get('username')
    email = request.data.get('email')
    password = request.data.get('password')
    if not username or not password:
        return Response({'error': 'Faltan campos obligatorios'}, status=status.HTTP_400_BAD_REQUEST)
    if User.objects.filter(username=username).exists():
        return Response({'error': 'El usuario ya existe'}, status=status.HTTP_400_BAD_REQUEST)
    user = User.objects.create_user(username=username, email=email, password=password, is_staff=False, is_superuser=False)
    return Response({'mensaje': 'Usuario creado exitosamente'}, status=status.HTTP_201_CREATED)

@api_view(['POST'])
def recuperar_password(request):
    return Response({'mensaje': 'Instrucciones enviadas'})
