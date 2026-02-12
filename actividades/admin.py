from django.contrib import admin
from .models import Actividad

# Registramos el modelo Actividad en el panel de administración
@admin.register(Actividad)
class ActividadAdmin(admin.ModelAdmin):
    # Columnas que se mostrarán en la lista del admin
    list_display = ('titulo', 'estado', 'fecha_creacion', 'fecha_actualizacion')

    # Filtros laterales para buscar por estado
    list_filter = ('estado',)

    # Barra de búsqueda para localizar actividades por título o descripción
    search_fields = ('titulo', 'descripcion')