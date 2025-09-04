# Create your views here.
# zoo_api/views.py

# Importaciones necesarias
from django.shortcuts import render
from rest_framework import viewsets
from .models import Zoo, Animal, Familia
from .serializers import ZooListSerializer, ZooCreateUpdateSerializer, AnimalSerializer, FamiliaSerializer


# ViewSets para los modelos Zoo, Animal y Familia
# Utilizamos diferentes serializers para las operaciones de listado y creación/actualización
# Los ViewSets proporcionan automáticamente las acciones CRUD básicas

class FamiliaViewSet(viewsets.ModelViewSet):
    queryset = Familia.objects.all()
    serializer_class = FamiliaSerializer

class AnimalViewSet(viewsets.ModelViewSet):
    queryset = Animal.objects.all()
    serializer_class = AnimalSerializer
    
class ZooViewSet(viewsets.ModelViewSet):
    queryset = Zoo.objects.all()

    def get_serializer_class(self):
        if self.action in ['list', 'retrieve']:
            return ZooListSerializer
        return ZooCreateUpdateSerializer