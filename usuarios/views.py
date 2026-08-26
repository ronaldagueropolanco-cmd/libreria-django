from django.shortcuts import get_object_or_404, render, redirect
from django.urls import reverse
from .forms import RegistroForm
from django.contrib.auth.views import LoginView
from django.contrib.auth import logout
from .models import Carrito
from Libreria.models import Libro
from django.contrib.auth.decorators import login_required
from django.contrib import messages

# Definimos una vista para el registro
def registro(request):
    # Preguntamos si la peticion del usuario es de metodo POST
    if request.method == "POST":
        # Creamos un objeto form con los datos del usuario
        form = RegistroForm(request.POST)

        # Validamos el formulario
        if form.is_valid():
            # Guardamos
            form.save()

            # Rediriguimos al login
            return redirect('login')
        # Si el metodo no es POST es GET
    else:
        # Creamos el formulario vacio
        form = RegistroForm()
        # Enviamos el formulario al template
    return render(request, "usuarios/registro.html", {"form": form})

# Creamos una vista basada en clase, heredamos de la clase de logins de django
class MiLoginView(LoginView):
    # Le decimos el nombre del template del login
    template_name = "usuarios/login.html"

    # Creamos un metodo en la clase para rediriguir
    def get_success_url(self):
        # Le damos la ruta a la que lo va a rediriguir
        return reverse('listaLibros')

def LogoutView(request):
    logout(request)
    return redirect('login')

@login_required(login_url='login')
def AgregarAlCarrito(request, id):
    carrito, created = Carrito.objects.get_or_create(usuario=request.user)

    libro = get_object_or_404(Libro, id=id)
    carrito.libros.add(libro)

    return redirect('Ver_Carrito')

@login_required(login_url='login')
def verCarrito(request):
    carrito, created = Carrito.objects.get_or_create(usuario=request.user)

    libros = carrito.libros.all()
    return render(request, "usuarios/Carrito.html", {"carrito": carrito, "libros": libros})

def eliminarLibroCarrito(request, id):
    carrito = get_object_or_404(Carrito, usuario=request.user)
    libro = get_object_or_404(carrito.libros, id=id)

    carrito.libros.remove(libro)
    return redirect('Ver_Carrito')