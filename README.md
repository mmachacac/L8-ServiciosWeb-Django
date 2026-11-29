# Laboratorio 08 · Servicios web con Django

Proyecto de Desarrollo de Aplicaciones Empresariales de Tecsup. Implementa una API de series con `APIView` y una API de categorías y productos con vistas genéricas de Django REST Framework. Incluye una consulta de productos con autenticación básica.

## Instalación y ejecución

Desde la raíz del repositorio, ejecuta en PowerShell con Python 3.14:

```powershell
python -m venv venv
.\venv\Scripts\python.exe -m pip install -r requirements.txt
.\venv\Scripts\python.exe lab08\manage.py migrate
.\venv\Scripts\python.exe lab08\manage.py loaddata lab08\fixtures\datos_laboratorio.json
.\venv\Scripts\python.exe lab08\manage.py check
.\venv\Scripts\python.exe lab08\manage.py runserver
```

Para reproducir el estado del laboratorio, carga la fixture en una base recién migrada. Contiene ocho series, cuatro categorías y doce productos con sus IDs originales. Las fotos referenciadas están en `lab08/media/` y Django las sirve en desarrollo bajo `/media/`.

## Endpoints

La dirección local es `http://127.0.0.1:8000`.

| Ruta | Métodos | Acceso |
| --- | --- | --- |
| `/` | GET | Público |
| `/serie` | GET, POST | Público |
| `/serie/<serie_id>` | GET, PUT, DELETE | Público |
| `/api/categorias/` | GET, POST | Público |
| `/api/categorias/<pk>/` | GET, PUT, PATCH, DELETE | Público |
| `/api/productos/` | GET, POST | Público |
| `/api/productos/<pk>/` | GET, PUT, PATCH, DELETE | Público |
| `/api/productos/protegido/` | GET | Basic Auth |

Para registrar un producto, envía `categoria` como el ID de una categoría existente, junto con `nombre`, `precio` y `pub_date` en formato ISO 8601. `stock` vale cero por defecto. Para adjuntar una foto opcional, usa `multipart/form-data` y el campo `foto`.

Para probar el endpoint protegido, crea un usuario local de forma interactiva con `.\venv\Scripts\python.exe lab08\manage.py createsuperuser`. En Postman, selecciona **Basic Auth** y usa las credenciales de ese usuario. La solicitud debe devolver `200 OK` con credenciales válidas y `401 Unauthorized` sin ellas.
