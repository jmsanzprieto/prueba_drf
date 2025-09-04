# TEST Zoo API

Este proyecto implementa una API de gestión para zoológicos y animales, desarrollada con Django Rest Framework (DRF), PostgreSQL y Docker. El objetivo principal es proporcionar un sistema CRUD (Crear, Leer, Actualizar, Borrar) para zoológicos, cumpliendo con los requerimientos específicos de un listado y la capacidad de asociar animales por su nombre científico en la creación.

---

### 📋 Requerimientos Técnicos y Tecnologías

* **Django 5.0.3**: Framework web para Python.
* **Django Rest Framework (DRF)**: Framework para construir apps basadas en API
* **PostgreSQL**: Base de datos.
* **Docker y Docker Compose**: Entorno de virtualizacion. Versión usada (Docker version 28.4.0, build d8eb465)
* **Python 3.11**: 
* **Postman**: Herramienta utilizada para documentar y probar los endpoints de la API.

---

### 🚀 Configuración del Entorno y Ejecución

Asegúrate de tener Docker y Docker Compose instalados en tu sistema.

1.  **Clonar el repositorio**:
    ```bash
    git clone [https://github.com/jmsanzprieto/prueba_drf.git](https://github.com/tu-usuario/prueba_drf.git)
    cd nombre-del-repo
    ```

2.  **Construir y levantar los contenedores**:
    ```bash
    docker compose up --build -d
    ```
    Esto instalará todas las dependencias (`requirements.txt`) y levantará los servicios de la aplicación y la base de datos.

4.  **Ejecutar migraciones y cargar datos iniciales**:
    Abre una nueva terminal en el mismo directorio y ejecuta los siguientes comandos para preparar la base de datos:
    ```bash
    # Ejecutar las migraciones de Django
    docker compose exec web python manage.py makemigrations zoo_api
    docker compose exec web python manage.py migrate

    # Cargar los datos iniciales de animales y familias
    docker compose exec web python manage.py loaddata initial_data.json

    # (Opcional) Crear un superusuario para el panel de administración
    docker compose exec web python manage.py createsuperuser
    ```

---

### 💡 Uso de la API y Endpoints

Una vez que el servidor esté levantado, la API estará disponible en `http://127.0.0.1:8000/api/`.

#### Endpoints Disponibles:

* **`GET /api/zoos/`**: Lista todos los zoológicos, incluyendo la cantidad de animales y un listado de los animales agrupados por familia.
* **`POST /api/zoos/`**: Crea un nuevo zoológico. Acepta una lista de nombres científicos de animales para asociarlos en la misma petición.
* **`GET /api/zoos/{id}/`**: Recupera los detalles de un zoológico específico.
* **`PUT /api/zoos/{id}/`**: Actualiza completamente un zoológico.
* **`PATCH /api/zoos/{id}/`**: Actualiza parcialmente un zoológico.
* **`DELETE /api/zoos/{id}/`**: Elimina un zoológico.

---

### 📝 Colección de Postman

Una colección de Postman (`Postman_collection.json`) se ha incluido en el repositorio para facilitar las pruebas. 

1.  Abre Postman.
2.  Haz clic en **`Importar`**.
3.  Selecciona el archivo `Postman_collection.json` en la raíz del proyecto.
4.  La colección **"TEST Zoo API"** estará lista para ser utilizada.

---

### 👨‍💻 Detalles de la Implementación

* **Serializers**: Se utilizaron serializers separados para las operaciones de lectura (`ZooListSerializer`) y escritura (`ZooCreateUpdateSerializer`), siguiendo el principio de segregación de responsabilidades. Esto permite una validación más estricta en la escritura sin complicar la respuesta de lectura.
* **Vistas**: El `ZooViewSet` utiliza el método `get_serializer_class` para conmutar entre los serializers según la acción de la petición (`list`, `create`, etc.).
* **Relaciones**: Se implementó una relación `ManyToManyField` entre `Zoo` y `Animal` para indicar de forma precisa que un animal puede pertenecer a varios zoológicos, aunque solo sea parte de una familia.
* **Administrador**: Los modelos de la aplicación están registrados en el panel de administración de Django (`admin.py`), permitiendo la gestión de datos desde la interfaz de usuario por defecto.

---
