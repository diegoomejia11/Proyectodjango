from django.shortcuts import render
from .models import Tarea



def tareas_view(request):
    tareas = Tarea.objects.all()
    return render(request, 'tareas/index.html', {'tareas': tareas})
    

