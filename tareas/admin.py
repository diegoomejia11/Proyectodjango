from django.contrib import admin
from .models import Tarea
@admin.register(Tarea)
class TareaAdmin(admin.ModelAdmin):
    list_display = ('titulo', 'descripcion', 'completada', 'fecha_vencimiento', 'prioridad', 'etiquetas')
    search_fields = ('titulo', 'prioridad', 'etiquetas')
