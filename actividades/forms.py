from django import forms
from .models import Actividad

# Creamos un formulario basado en el modelo Actividad
class ActividadForm(forms.ModelForm):
    class Meta:
        model = Actividad  # Modelo al que está asociado el formulario
        fields = ['titulo', 'descripcion', 'estado']  # Campos que se mostrarán
        labels = {  # Etiquetas en español para los campos
            'titulo': 'Título',
            'descripcion': 'Descripción',
            'estado': 'Estado',
        }
        widgets = {  # Estilos de los campos usando Bootstrap
            'titulo': forms.TextInput(attrs={'class': 'form-control'}),
            'descripcion': forms.Textarea(attrs={'class': 'form-control'}),
            'estado': forms.Select(attrs={'class': 'form-control'}),
        }