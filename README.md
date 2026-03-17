🛒 E-commerce API (FastAPI)Esta es una API RESTful construida con FastAPI para la gestión de productos en un entorno de comercio electrónico. Permite realizar operaciones CRUD (Crear, Leer, Actualizar y Borrar) utilizando una base de datos en memoria.🚀 CaracterísticasDocumentación Automática: Generada con Swagger UI y ReDoc.Validación de Datos: Uso de Pydantic para asegurar la integridad de los modelos.Tipado Estático: Aprovecha las ventajas de Python 3.10+ para un código más robusto.🛠️ Instalación y ConfiguraciónSigue estos pasos para poner en marcha el proyecto localmente:1. Clonar el repositorioBashgit clone https://github.com/tu-usuario/tu-repositorio.git
cd tu-repositorio
2. Crear un entorno virtualBashpython -m venv venv
# En Windows:
source venv/Scripts/activate
# En Linux/Mac:
source venv/bin/activate
3. Instalar dependenciasAsegúrate de tener un archivo requirements.txt con: fastapi, uvicorn y pydantic.Bashpip install -r requirements.txt
🖥️ EjecuciónPara iniciar el servidor de desarrollo, ejecuta el siguiente comando desde la raíz del proyecto:Bashuvicorn app.main:app --reload
El servidor se iniciará en http://127.0.0.1:8000.📖 Documentación Interactiva (Swagger)Una de las mayores ventajas de esta API es su documentación interactiva. Una vez que el servidor esté corriendo, puedes acceder a:Swagger UI: http://127.0.0.1:8000/docs - Ideal para probar los endpoints directamente desde el navegador.ReDoc: http://127.0.0.1:8000/redoc - Documentación técnica más limpia y detallada.🛣️ Endpoints PrincipalesMétodoRutaDescripciónGET/productsLista todos los productos (con filtros opcionales).GET/products/{id}Obtiene los detalles de un producto específico.POST/productsCrea un nuevo producto.PUT/products/{id}Actualiza un producto existente.DELETE/products/{id}Elimina un producto.📂 Estructura del ProyectoPlaintext.
├── app/
│   ├── __init__.py
│   ├── main.py        # Lógica principal y rutas
│   └── schemas.py     # Modelos de datos (Pydantic)
├── requirements.txt   # Dependencias del proyecto
└── README.md          # Instrucciones del proyecto
🧪 Ejemplo de Uso con curlPara crear un producto rápidamente desde tu terminal:Bashcurl -X 'POST' \
  'http://127.0.0.1:8000/products' \
  -H 'Content-Type: application/json' \
  -d '{
  "name": "Teclado Mecánico",
  "price": 85.50,
  "category": "Electronics"
}'