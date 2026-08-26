from django.contrib import messages

from django.shortcuts import get_object_or_404, render, redirect
from django.contrib.auth.decorators import login_required
from .models import Libro
from .forms import LibroForm

@login_required(login_url='login')
def listaLibros(request):
    # Hacemos una consulta para traer todos los libros
    libros = Libro.objects.all()
    # Creamos un diccionario con los libros para enviarlos al template
    context = {
        "libros": libros
    }
    # Enviamos los datos al template
    return render(request, 'libreria/listaLibros.html', context)

@login_required(login_url='login')
def detalleLibros(request, id):
    # Buscamos el libro
    libro = get_object_or_404(Libro, id=id)
    # Creamos un diccionario con el libro para enviarlos al template
    context = {
        "libro": libro
    }
    # Enviamos los datos al template
    return render(request, 'libreria/detalleLibros.html', context)

@login_required(login_url='login')
def CrearLibro(request):
    # Preguntamos el metodo de la peticion
    if request.method == "POST":
            # Enviamos los datos de las peticiones
            form = LibroForm(request.POST, request.FILES)
            # Validamos el formulario
            if form.is_valid():
                # Guardamos el formulario
                form.save()
                # Mostramos que se creo el libro y redirigimos al la plantilla de la lista de libros
                messages.success(request, "Libro creado correctamente.")
                return redirect('listaLibros')
            else:
                # Si no es valido mostramos un mensaje de error y enviamos el formualrio con los errores
                messages.error(request, "El formulario no es válido.")
                return render(request, "libreria/crearLibro.html", {"form": form})
    else:
        # Si el metodo es GET creamos el formulario vacio y lo enviamos al template
        form = LibroForm()
        return render(request, "libreria/crearLibro.html", {"form": form})

@login_required(login_url='login')
def EditarLibro(request, id):
    # Buscamos el libro que se quiere editar
    libro = get_object_or_404(Libro, id=id)

    if request.method == "POST":
        # Le pasamos instance=libro para actualizar el registro existente
        form = LibroForm(request.POST, request.FILES, instance=libro)
        if form.is_valid():
            form.save()
            messages.success(request, "Libro actualizado correctamente.")
            return redirect('listaLibros')
        else:
            messages.error(request, "El formulario no es válido.")
    else:
        # Al pasar instance=libro, el formulario se llena con los datos actuales
        form = LibroForm(instance=libro)

    # ¡Aquí reutilizamos exactamente el mismo template de creación!
    return render(request, "libreria/crearLibro.html", {"form": form, "libro": libro})


@login_required(login_url='login')
def EliminarLibro(request, id):
    libro = get_object_or_404(Libro, id=id)
    libro.delete()
    return redirect("listaLibros")

@login_required(login_url='login')
def LibrosModernos(request):
    libros = Libro.objects.filter(fecha_publicacion__gte="1967-05-30")
    return render(request, 'libreria/librosModernos.html', {"context": libros})