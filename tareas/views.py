from django.shortcuts import render
from django.http import HttpResponse

def tareas_view(request):
    return HttpResponse( 'hola mundo')
# Create your views here.
