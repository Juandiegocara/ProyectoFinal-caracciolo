# ProyectoFinal+caracciolo

Proyecto Django para entrega: Blog con modelos, forms, búsqueda y login.

## Requisitos Cumplidos
- Herencia de templates.
- 3 clases en models: Autor, Categoria, Posteo.
- Formularios para insertar en cada model.
- Formulario para buscar en BD.
- Readme con orden de prueba.

## Cómo Probar
1. Instala dependencias: pip install -r requirements.txt
2. Migraciones: python manage.py makemigrations && python manage.py migrate
3. Crea superuser: python manage.py createsuperuser
4. Corre server: python manage.py runserver
5. Ve a http://127.0.0.1:8000/
6. Login en /accounts/login/, crea en /crear_autor/, busca en /buscar_posteo/.

Notas: Usa el admin en /admin/ para ver datos. clave 123456
Nota: Proyecto terminado