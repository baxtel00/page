Proyecto: Web de recuerdos y cuentos — Tema Nocturno Romántico
Personalizado para: Axel y Mariel

Descripción
-----------
Sitio en Flask que muestra recuerdos (foto, fecha, nota) y cuentos (texto + audio).
Incluye un panel sencillo para subir recuerdos y cuentos sin tocar código.

Contenido del paquete
---------------------
- app.py: aplicación Flask
- config.py: configuración (ruta a base de datos SQLite y carpeta de uploads)
- models.py: modelos SQLAlchemy (Recuerdo, Cuento)
- templates/: plantillas Jinja2
- static/: CSS y JS (tema nocturno)
- instance/uploads/: carpeta donde se guardarán las imágenes y audios subidos por el panel
- requirements.txt: dependencias

Ejecutar localmente (Windows PowerShell)
----------------------------------------
1. Crear y activar entorno virtual:
   python -m venv venv
   .\venv\Scripts\Activate.ps1

2. Instalar dependencias:
   pip install -r requirements.txt

3. Inicializar base de datos:
   $env:FLASK_APP = 'app.py'
   flask init-db

4. Ejecutar la app:
   flask run

5. Abrir en el navegador: http://127.0.0.1:5000

Notas
-----
- Los archivos subidos desde el panel se guardan en instance/uploads/. Se sirven desde /uploads/<ruta>.
- Cambia SECRET_KEY en config.py o define la variable de entorno SECRET_KEY antes de desplegar en producción.
- Para nombres personalizados y dedicatoria, edita templates/index.html o el bloque correspondiente en templates.

Despliegue (breve guía)
-----------------------
- Render: crea un nuevo servicio tipo "Web Service", sube el repositorio (o con Git), establece el comando de inicio (por ejemplo: gunicorn app:app) y variables de entorno. Asegúrate de usar una base de datos persistente o configurar storage para uploads.
- PythonAnywhere: sube los archivos, crea una web app con Flask, apunta al archivo app.py. PythonAnywhere provee una carpeta estática y puedes ajustar rutas. Para archivos subidos (audios/imágenes) asegúrate de que la ruta instance/uploads sea writable.

¿Quieres que empaquete también un archivo .env con instrucciones o que añada autenticación básica al panel? Si sí, lo agrego antes de crear el zip.
