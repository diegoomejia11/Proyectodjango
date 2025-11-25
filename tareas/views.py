from django.shortcuts import render, get_object_or_404, redirect
from django.views.decorators.http import require_POST
from .models import Tarea
from .forms import TareaForm

def lista_y_crea(request):
    if request.method == 'POST':
        form = TareaForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('lista')
    else:
        form = TareaForm()

    pendientes = Tarea.objects.filter(completada=False).order_by('-fecha_creacion')
    completadas = Tarea.objects.filter(completada=True).order_by('-fecha_creacion')

    return render(request, 'tareas/index.html', {
        'form': form,
        'pendientes': pendientes,
        'completadas': completadas,
    })

def editar_tarea(request, pk):
    tarea = get_object_or_404(Tarea, pk=pk)
    if request.method == 'POST':
        form = TareaForm(request.POST, instance=tarea)
        if form.is_valid():
            form.save()
            return redirect('lista')
    else:
        form = TareaForm(instance=tarea)
    return render(request, 'tareas/editar.html', {'form': form, 'tarea': tarea})

@require_POST
def borrar_tarea(request, pk):
    tarea = get_object_or_404(Tarea, pk=pk)
    tarea.delete()
    return redirect('lista')

@require_POST
def completar_tarea(request, pk):
    tarea = get_object_or_404(Tarea, pk=pk)
    tarea.completada = True
    tarea.save()
    return redirect('lista')

@require_POST
def marcar_pendiente(request, pk):
    tarea = get_object_or_404(Tarea, pk=pk)
    tarea.completada = False
    tarea.save()
    return redirect('lista')
