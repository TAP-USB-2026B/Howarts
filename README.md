# Hogwarts Integrated Management System

Sistema web académico para gestionar estudiantes, casas, profesores, materias, biblioteca, evaluaciones, Quidditch, eventos y la Copa de las Casas.

Proyecto desarrollado por estudiantes de Técnicas Avanzadas de Programación de la Universidad de San Buenaventura Cali.

## Tecnologías

- Python 3.12+
- Django 6.1.3
- SQLite para desarrollo académico
- Bootstrap 5.3
- AdminLTE 4
- HTML, CSS y JavaScript

## Instalación

```bash
git clone <url-del-repositorio>
cd Howarts
python -m venv .venv
```

Activar el entorno virtual:

```bash
# Linux / macOS
source .venv/bin/activate

# Windows PowerShell
.venv\Scripts\Activate.ps1
```

Instalar dependencias:

```bash
pip install -r requirements.txt
```

Inicializar la base de datos y ejecutar el servidor:

```bash
cd Howarts_app
python manage.py migrate
python manage.py runserver
```

Abrir en el navegador: `http://127.0.0.1:8000/`

## Usuarios de ejemplo

Las migraciones crean automáticamente los usuarios, grupos y estudiantes asociados a sus casas. Todas las cuentas usan inicialmente la contraseña:

```text
12345678
```

Las cuentas disponibles están documentadas en [Context/usuarios.md](Context/usuarios.md).

## Rutas principales

| Ruta | Descripción |
|---|---|
| `/` | Landing pública |
| `/login/` | Inicio de sesión |
| `/dashboard/` | Dashboard AdminLTE según el rol |
| `/casas/gryffindor/` | Página de Gryffindor |
| `/casas/hufflepuff/` | Página de Hufflepuff |
| `/casas/ravenclaw/` | Página de Ravenclaw |
| `/casas/slytherin/` | Página de Slytherin |
| `/admin/` | Administración Django |

## Estructura relevante

```text
Howarts/
├── Context/                  # Especificaciones y usuarios de ejemplo
├── Howarts_app/
│   ├── Howarts_app/
│   │   ├── controllers/      # Controladores HTTP
│   │   ├── models/           # Modelos del dominio
│   │   ├── migrations/       # Migraciones y datos iniciales
│   │   ├── views.py
│   │   └── urls.py
│   ├── templates/            # Landing, login, layout y casas
│   └── static/               # CSS, JavaScript e imágenes
├── requirements.txt
└── README.md
```

## Migraciones

Las migraciones actuales crean:

- Usuarios y roles institucionales.
- Usuarios de ejemplo por casa.
- Perfil de estudiante con casa asociada.

Después de modificar modelos:

```bash
python manage.py makemigrations
python manage.py migrate
```

## Nota académica

Este proyecto es una implementación educativa para uso en clase. Las credenciales incluidas son únicamente de demostración y deben cambiarse antes de cualquier despliegue público.
