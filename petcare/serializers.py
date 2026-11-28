from rest_framework import serializers
from .models import Mascota, CitaMedica

class MascotaSerializer(serializers.ModelSerializer):
    propietario = serializers.ReadOnlyField(source='propietario.username')
    imagen = serializers.ImageField(max_length=None, use_url=True, required=False)

    class Meta:
        model = Mascota
        fields = ['id', 'nombre', 'especie', 'raza', 'edad', 'imagen', 'propietario', 'fecha_registro']

class CitaMedicaSerializer(serializers.ModelSerializer):
    class Meta:
        model = CitaMedica
        fields = '__all__'
