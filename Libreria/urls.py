from django.urls import path
from . import views

urlpatterns = [
    # Rutas de libros
    path('', views.listaLibros, name="listaLibros"),
    path('detalle/<int:id>/', views.detalleLibros, name='detalleLibros'),
    path('crear/', views.CrearLibro, name="crearLibros"),
    path('editar/<int:id>/', views.EditarLibro, name='editarLibro'),
    path('eliminar/<int:id>/', views.EliminarLibro, name='eliminarLibro'),
    path('libroModernos', views.LibrosModernos, name='libros_modernos'),
]