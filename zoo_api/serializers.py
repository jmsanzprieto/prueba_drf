# zoo_api/serializers.py
# Serializers para los modelos de Zoo, Animal y Familia
# Utilizamos diferentes serializers para las operaciones de listado y creación/actualización

# Importaciones necesarias 
from rest_framework import serializers
from .models import Zoo, Animal, Familia

# Serializer para el modelo Animal y Familia
# Se utiliza en el serializer de Zoo para mostrar detalles de los animales
# y familias asociadas
class AnimalSerializer(serializers.ModelSerializer):
    class Meta:
        model = Animal
        fields = '__all__'

# Serializer para el modelo Familia
# Se utiliza en el serializer de Animal para mostrar detalles de la familia
# asociada
class FamiliaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Familia
        fields = '__all__'

# Serializer para el modelo Zoo
# Se utiliza para las operaciones de listado, incluye campos adicionales
# como la cantidad de animales y un desglose de animales por familia
# También se utiliza para las operaciones de creación y actualización,
class ZooListSerializer(serializers.ModelSerializer):
    cantidad_animales = serializers.SerializerMethodField()
    animales_por_familia = serializers.SerializerMethodField()

    class Meta:
        model = Zoo
        fields = ['id', 'nombre', 'ciudad', 'pais', 'tamano_m2', 'presupuesto_anual', 'cantidad_animales', 'animales_por_familia']

    def get_cantidad_animales(self, obj):
        return obj.animales.count()

    def get_animales_por_familia(self, obj):
        animales = obj.animales.select_related('familia').all().order_by('familia__nombre')
        familias_dict = {}
        for animal in animales:
            familia_nombre = animal.familia.nombre
            if familia_nombre not in familias_dict:
                familias_dict[familia_nombre] = []
            familias_dict[familia_nombre].append(animal.nombre_vulgar)
        return familias_dict

# Serializer para creación y actualización de Zoo
# Permite asociar animales a un zoo mediante una lista de nombres científicos
# de animales
# El campo 'animales_nombres_cientificos' es write-only y no se incluye en las
# respuestas
class ZooCreateUpdateSerializer(serializers.ModelSerializer):
    animales_nombres_cientificos = serializers.ListField(
        child=serializers.CharField(max_length=100), write_only=True
    )

    class Meta:
        model = Zoo
        fields = ['id', 'nombre', 'ciudad', 'pais', 'tamano_m2', 'presupuesto_anual', 'animales_nombres_cientificos']

    def create(self, validated_data):
        animales_cientificos = validated_data.pop('animales_nombres_cientificos')
        zoo = Zoo.objects.create(**validated_data)
        
        # Asocia los animales existentes
        animales = Animal.objects.filter(nombre_cientifico__in=animales_cientificos)
        zoo.animales.set(animales)
        
        return zoo

    def update(self, instance, validated_data):
        animales_cientificos = validated_data.pop('animales_nombres_cientificos', None)
        
        # Actualiza los campos estándar
        instance.nombre = validated_data.get('nombre', instance.nombre)
        instance.ciudad = validated_data.get('ciudad', instance.ciudad)
        instance.pais = validated_data.get('pais', instance.pais)
        instance.tamano_m2 = validated_data.get('tamano_m2', instance.tamano_m2)
        instance.presupuesto_anual = validated_data.get('presupuesto_anual', instance.presupuesto_anual)
        instance.save()
        
        # Actualiza los animales asociados si se proporcionan
        if animales_cientificos is not None:
            animales = Animal.objects.filter(nombre_cientifico__in=animales_cientificos)
            instance.animales.set(animales)
        
        return instance