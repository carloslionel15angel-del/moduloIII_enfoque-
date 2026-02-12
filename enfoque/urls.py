# project_name/urls.py

from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    
    # AÑADE ESTA LÍNEA para que tu app sea la página principal (la raíz '/')
    # Esto busca el archivo 'urls.py' dentro de la carpeta 'muduloIII_enfoque'
    path('', include('actividades.urls')),
    ]
