from django.shortcuts import render, get_object_or_404, redirect
from .models import Actividad
from .forms import ActividadForm

def lista_actividades(request):
    actividades = Actividad.objects.all()
    return render(request, 'actividades/lista.html', {'actividades': actividades})

def agregar_actividad(request):
    if request.method == 'POST':
        form = ActividadForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('lista_actividades')
    else:
        form = ActividadForm()
    return render(request, 'actividades/agregar.html', {'form': form})

def editar_actividad(request, pk):
    actividad = get_object_or_404(Actividad, pk=pk)
    if request.method == 'POST':
        form = ActividadForm(request.POST, instance=actividad)
        if form.is_valid():
            form.save()
            return redirect('lista_actividades')
    else:
        form = ActividadForm(instance=actividad)
    return render(request, 'actividades/editar.html', {'form': form})

def eliminar_actividad(request, pk):
    actividad = get_object_or_404(Actividad, pk=pk)
    if request.method == 'POST':
        actividad.delete()
        return redirect('lista_actividades')
    return render(request, 'actividades/eliminar.html', {'actividad': actividad})