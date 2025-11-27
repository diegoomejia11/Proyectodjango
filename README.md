### Modelado y Programación: Proyecto Final - Agenda Web con Django

### Integrantes:
    * Cisneros Tenorio Diego Alexander
    * José Manuel Núñez Ruíz
    * Diego Mejia Arroyo
    
### Agenda Web con Django
    Para ejecutar este programa:
    1. Active su entorno virtual.
    2. Use el comando: **`python manage.py runserver`**. Esto correrá el servidor.
    
    Dentro del programa se mostrará la Agenda de Tareas con 3 apartados:

### 1. Primer Apartado: Formulario de Creación de Tareas
    Permite agregar nuevas tareas mediante un formulario. Se deben considerar los siguientes campos:
    
    **a) Título:** Es un campo obligatorio. Máximo de 50 caracteres.
    **b) Descripción:** Es un campo opcional. No tiene límite de caracteres.
    **c) Prioridad:** Es opcional. Se debe colocar un número entre 0 y 5 para crear la tarea correctamente.
    **d) Vencimiento:** Es opcional. Se muestra una fecha sugerida para la entrega por defecto, pero se puede modificar y/o dejar en blanco el espacio para una tarea sin fecha límite.   Considérese que no se pueden seleccionar fechas de entrega anteriores a la actual.
    **e) Etiquetas:** Es opcional. Máximo 50 caracteres.
    **f) Marcar como completada:** Indica el apartado al que se agregará la tarea. Si se presiona, se agregará la tarea a la lista de tareas completadas; en otro caso, se agregará a la lista de     tareas pendientes.

### 2. Segundo Apartado: Tareas Pendientes
    Muestra el número y la lista de tareas pendientes.

     **a) Visualización:** Se muestran los elementos (no vacíos) de cada tarea. En el orden: Título, prioridad, fecha de vencimiento, descripción y etiquetas.
     **b) Orden:** Las tareas se encuentran ordenadas por orden de prioridad, de mayor a menor.
     **c) Botones:** Cada tarea tiene asignada 3 botones:
        **Marcar como completada:** Mueve la tarea al apartado de tareas completadas.
        **Editar:** Redirige al usuario a una página con los campos abiertos para su modificación.
        **Eliminar:** Elimina la tarea.

### 3. Tercer Apartado: Tareas Completadas
Muestra el número y la lista de tareas completadas.

    **a) Visualización:** Se muestran los apartados: Título, prioridad y descripción.
    **b) Orden:** Las tareas se encuentran ordenadas por orden de prioridad, de mayor a menor.
    **c) Botones:** Cada tarea tiene asignada 2 botones:
         **Marcar como pendiente:** Mueve la tarea al apartado de tareas pendientes.
         **Eliminar:** Elimina la tarea.
    
### Posibles Mejoras:
    1.  **Navegación:** Notemos que los apartados del programa se muestran en la misma vista. Una posible 
    mejora es crear una página principal en la cual se pueda acceder libremente a cada apartado por separado.
    2.  **Ordenamiento:** Notemos que las tareas únicamente están ordenadas por prioridad. Una posible mejora 
    es permitir que el usuario ordene las tareas bajo su propio criterio: título, fecha de vencimiento, descripción.
    3.  **Búsqueda:** En caso de agregar múltiples tareas se vuelve complicado identificarlas. Una posible mejora es
    agregar un buscador que permita encontrar tareas.
    4.  **Multi-Usuario:** Notemos que la página sirve únicamente para un usuario. Una posible mejora es implementar
    un sistema de autenticación para que cada usuario tenga sus propias tareas.
    
