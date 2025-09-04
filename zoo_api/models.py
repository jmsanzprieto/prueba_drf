# Create your models here.
# zoo_api/models.py
from django.db import models

# Modelo de Familia de animales
class Familia(models.Model):
    nombre = models.CharField(max_length=100, unique=True)

    def __str__(self):
        return self.nombre

# Modelo de Animal
class Animal(models.Model):
    nombre_vulgar = models.CharField(max_length=100)
    nombre_cientifico = models.CharField(max_length=100, unique=True)
    familia = models.ForeignKey(Familia, on_delete=models.CASCADE)
    en_peligro_de_extincion = models.BooleanField(default=False)

    def __str__(self):
        return self.nombre_cientifico

#Modelo de Zoo
class Zoo(models.Model):
    nombre = models.CharField(max_length=200)
    ciudad = models.CharField(max_length=100)
    pais = models.CharField(max_length=100)
    tamano_m2 = models.IntegerField(default=0)
    presupuesto_anual = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    # Un zoo puede tener muchos animales y un animal puede estar en muchos zoos
    animales = models.ManyToManyField(Animal, related_name='zoos', blank=True)

    def __str__(self):
        return self.nombre