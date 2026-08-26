from django.urls import path
from . import views

urlpatterns = [
    # Rutas de usuario y carito de usuario
    path('registro/', views.registro, name="registro"),
    path('login/', views.MiLoginView.as_view(), name="login"),
    path('logout/', views.LogoutView, name='logout'),

    path('agregarLibro/<int:id>/', views.AgregarAlCarrito, name="Agregar_Al_Carrito"),
    path('verCarrito/', views.verCarrito, name="Ver_Carrito"),
    path('eliminarLibro/<int:id>/', views.eliminarLibroCarrito, name="eliminar_libro")
]