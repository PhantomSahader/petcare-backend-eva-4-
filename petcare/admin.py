from django.contrib import admin
from .models import Mascota, CitaMedica

@admin.register(Mascota)
class MascotaAdmin(admin.ModelAdmin):
    list_display = ('id', 'nombre', 'especie', 'raza', 'edad', 'fecha_registro', 'propietario')
    list_filter = ('especie', 'fecha_registro')
    search_fields = ('nombre', 'especie', 'raza')

@admin.register(CitaMedica)
class CitaMedicaAdmin(admin.ModelAdmin):
    list_display = ('id', 'mascota', 'fecha', 'motivo', 'estado')
    list_filter = ('estado', 'fecha')
    search_fields = ('motivo',)
