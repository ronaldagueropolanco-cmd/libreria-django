# Importamos las herramientas de usuario
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from django import forms

# Heredamos del formulario para crear usuarios que usa el modelo User para crear los campos
class RegistroForm(UserCreationForm):
    # Creamos un nuevo campo en nuestro formulario RegistroForm
    email = forms.EmailField(required=True, widget=forms.EmailInput(attrs={'placeholder': 'correo@ejemplo.com'}))

    # Definimos el comportamiento de nuestro formulario
    class Meta:
        # Le decimos el model que usara como referencia
        model = User
        # Le decimos los campos que queremos mostrar
        fields = ['username', 'email']