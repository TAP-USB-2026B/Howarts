# Models

Aquí se definen las entidades persistentes del sistema.

Convención recomendada:

- Un modelo por archivo (`student.py`, `teacher.py`, `house.py`).
- Usar nombres de clase en singular: `Student`, `House`, `Subject`.
- Agregar cada modelo a `models/__init__.py` cuando deba ser accesible desde el paquete.
- Ejecutar después de cada cambio:

```bash
python manage.py makemigrations
python manage.py migrate
```

