from django.urls import path
from . import views

urlpatterns = [
    path('', views.lista_y_crea, name='lista'),
    path('editar/<int:pk>/', views.editar_tarea, name='editar'),
    path('borrar/<int:pk>/', views.borrar_tarea, name='borrar'),
    path('completar/<int:pk>/', views.completar_tarea, name='completar'),
    path('pendiente/<int:pk>/', views.marcar_pendiente, name='pendiente'),
]

