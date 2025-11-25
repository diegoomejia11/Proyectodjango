from django import forms
from .models import Tarea

class TareaForm(forms.ModelForm):
    class Meta:
        model = Tarea
        fields = ['titulo', 'descripcion', 'completada', 'fecha_vencimiento', 'prioridad', 'etiquetas']
        widgets = {
            'titulo': forms.TextInput(attrs={
                'placeholder': 'Título',
                'autofocus': True,
                'class': 'control-formulario'
            }),
            'descripcion': forms.Textarea(attrs={
                'placeholder': 'Descripción (opcional)',
                'rows': 3,
                'class': 'control-formulario'
            }),
            'completada': forms.CheckboxInput(attrs={'class': 'check-input'}),
            'fecha_vencimiento': forms.DateTimeInput(attrs={
                'type': 'datetime-local',
                'class': 'control-formulario'
            }),
            'prioridad': forms.NumberInput(attrs={
                'min': 0, 'max': 5,
                'placeholder': 'Prioridad 0-5',
                'class': 'control-formulario'
            }),
            'etiquetas': forms.TextInput(attrs={
                'placeholder': 'etiquetas separadas por comas',
                'class': 'control-formulario'
            }),
        }
        labels = {
            'titulo': '',
            'descripcion': '',
            'completada': '',
            'fecha_vencimiento': '',
            'prioridad': '',
            'etiquetas': '',
        }

