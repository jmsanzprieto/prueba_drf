"""zoo_project URL Configuration

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/4.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""

# zoo_project/urls.py
# Importaciones necesarias
from django.contrib import admin
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from zoo_api.views import ZooViewSet, AnimalViewSet, FamiliaViewSet

# Configuración del router para las rutas de la API
# Cada ViewSet se registra con una ruta específica
router = DefaultRouter()
router.register(r'zoos', ZooViewSet)
router.register(r'animales', AnimalViewSet)
router.register(r'familias', FamiliaViewSet)

# Definición de las rutas del proyecto
# La ruta 'api/' incluye todas las rutas generadas por el router
urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include(router.urls)),
]