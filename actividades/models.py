from django.db import models

# Definimos el modelo Actividad, que será una tabla en la base de datos
class Actividad(models.Model):
    # Campo de texto corto para el título de la actividad
    titulo = models.CharField(max_length=150)

    # Campo de texto largo para la descripción detallada
    descripcion = models.TextField()

    # Campo con opciones predefinidas para el estado de la actividad
    estado = models.CharField(
        max_length=12,
        choices=[
            ('pendiente', 'Pendiente'),
            ('en_progreso', 'En progreso'),
            ('completada', 'Completada')
        ],
        default='pendiente'  # Valor por defecto
    )

    # Fecha de creación (se guarda automáticamente al crear el registro)
    fecha_creacion = models.DateTimeField(auto_now_add=True)

    # Fecha de actualización (se guarda automáticamente cada vez que se modifica)
    fecha_actualizacion = models.DateTimeField(auto_now=True)

    # Método que devuelve el título como representación legible del objeto
    def __str__(self):
        return self.titulo
