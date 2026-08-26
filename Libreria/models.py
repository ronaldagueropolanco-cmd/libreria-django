from django.db import models

class Libro(models.Model):
    titulo = models.CharField(max_length=50)
    precio = models.DecimalField(max_digits=5, decimal_places=2)
    fecha_publicacion = models.DateField()
    sipnosis = models.TextField()
    genero = models.ManyToManyField("Genero")
    imagen = models.ImageField(upload_to='media/', blank=True, null=True)

    def __str__(self):
        return self.titulo

class Genero(models.Model):
    tipoGenero = models.CharField(max_length=50)

    def __str__(self):
        return self.tipoGenero