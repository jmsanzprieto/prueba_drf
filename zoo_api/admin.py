
# Register your models here.
# zoo_api/admin.py
from django.contrib import admin
from .models import Familia, Animal, Zoo


# Registramos los modelos en la parte de administración para que sean gestionables
admin.site.register(Familia)
admin.site.register(Animal)
admin.site.register(Zoo)
