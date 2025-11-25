from django.core.validators import MinValueValidator, MaxValueValidator
from django.db import models

class Tarea(models.Model):
    titulo = models.CharField(max_length=50)
    descripcion = models.TextField()
    completada = models.BooleanField(default=False)  # <-- agregado default
    fecha_creacion = models.DateTimeField(auto_now_add=True)
    fecha_vencimiento = models.DateTimeField(null=True, blank=True)
    prioridad = models.IntegerField(
        validators=[MinValueValidator(0), MaxValueValidator(5)],
        default=0,  # <-- agregado default
    )
    etiquetas = models.CharField(max_length=50, blank=True)

    def __str__(self):
        return self.titulo

    
  
