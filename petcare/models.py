from django.db import models
from django.contrib.auth.models import User

class Mascota(models.Model):
    nombre = models.CharField(max_length=100)
    especie = models.CharField(max_length=100)
    raza = models.CharField(max_length=100, blank=True, null=True)
    edad = models.PositiveIntegerField(default=0)
    imagen = models.ImageField(upload_to='mascotas/', blank=True, null=True)
    propietario = models.ForeignKey(User, on_delete=models.CASCADE, related_name='mascotas')
    fecha_registro = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.nombre

class CitaMedica(models.Model):
    mascota = models.ForeignKey(Mascota, on_delete=models.CASCADE, related_name='citas')
    fecha = models.DateTimeField()
    motivo = models.TextField()
    estado = models.CharField(max_length=50, default='Pendiente')

    def __str__(self):
        return f"Cita para {self.mascota.nombre} el {self.fecha}"
