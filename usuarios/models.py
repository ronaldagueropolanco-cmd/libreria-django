from django.db import models
from django.contrib.auth.models import User
from Libreria.models import Libro

class Carrito(models.Model):
    usuario = models.OneToOneField(User, on_delete=models.CASCADE)
    libros = models.ManyToManyField(Libro, blank=True)

    def __str__(self):
        return f"Carrito de {self.user.username}"