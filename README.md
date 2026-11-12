# 🏰 Hogwarts Integrated Management System (HIMS)

<div align="center">

![Hogwarts Banner](docs/images/hogwarts-banner.jpg)

## Hogwarts School of Witchcraft and Wizardry
### Integrated Management Platform

[![Python](https://img.shields.io/badge/Python-3.13+-3776AB?style=for-the-badge&logo=python)](https://python.org)
[![Django](https://img.shields.io/badge/Django-5.x-092E20?style=for-the-badge&logo=django)](https://djangoproject.com)
[![PostgreSQL](https://img.shields.io/badge/PostgreSQL-17+-336791?style=for-the-badge&logo=postgresql)](https://postgresql.org)
[![License](https://img.shields.io/badge/License-Academic-blue?style=for-the-badge)](#license)

</div>

---

# 📖 Descripción

**Hogwarts Integrated Management System (HIMS)** es una plataforma web desarrollada para modelar la operación completa del Colegio Hogwarts de Magia y Hechicería.

El proyecto forma parte de la asignatura:

## 🎓 Técnicas Avanzadas de Programación

**Universidad de San Buenaventura (USB)**

Su objetivo es servir como caso de estudio para la aplicación de conceptos modernos de ingeniería de software tales como:

- Domain Driven Design (DDD)
- Clean Architecture
- Programación Orientada a Objetos
- Patrones de Diseño
- Desarrollo Web con Django
- Arquitectura Modular
- Gestión de Roles y Permisos
- Experiencia de Usuario (UX)
- Integración Continua
- Desarrollo Guiado por Especificaciones

---

# 🎯 Objetivos Académicos

A través del desarrollo de este proyecto los estudiantes podrán practicar:

✅ Análisis de Requerimientos

✅ Diseño de Software

✅ Arquitectura Empresarial

✅ Programación Web Moderna

✅ Desarrollo Backend con Django

✅ Modelado de Bases de Datos

✅ Gestión de Usuarios y Seguridad

✅ Aplicación de Patrones de Diseño

✅ Diseño de Interfaces Web

✅ Pruebas Automatizadas

✅ DevOps e Integración Continua

---

# 🏰 Vista General del Proyecto

El sistema permitirá administrar:

- Estudiantes
- Profesores
- Casas
- Materias
- Biblioteca
- TIMO (O.W.L.)
- ÉXTASIS (N.E.W.T.)
- Lechuzas
- Admisiones
- Quidditch
- Enfermería
- Conserjería
- Eventos
- Sistema de Puntos
- Copa de las Casas

---

# 📸 Capturas Esperadas

## Landing Page

![Landing](docs/images/landing-page.png)

Portal público para visitantes y futuros estudiantes.

---

## Login

![Login](docs/images/login-screen.png)

Acceso para usuarios registrados.

---

## Dashboard Principal

![Dashboard](docs/images/dashboard-main.png)

Vista principal inspirada en el Castillo de Hogwarts.

---

## Copa de las Casas

![House Cup](docs/images/house-cup-dashboard.png)

Visualización mediante relojes de arena mágicos.

---

## Sistema de Lechuzas

![Owl Post](docs/images/owl-post.png)

Mensajería institucional inspirada en Owl Post.

---

## Biblioteca

![Library](docs/images/library-module.png)

Catálogo y préstamos de libros mágicos.

---

# 🏛 Arquitectura

## Arquitectura General

```text
┌─────────────────────────────┐
│        Presentation         │
│  Django Views + Templates   │
└─────────────┬───────────────┘
              │
┌─────────────▼───────────────┐
│        Application          │
│        Use Cases            │
└─────────────┬───────────────┘
              │
┌─────────────▼───────────────┐
│          Domain             │
│ Business Rules & Entities   │
└─────────────┬───────────────┘
              │
┌─────────────▼───────────────┐
│      Infrastructure         │
│ DB, Email, Storage, APIs    │
└─────────────────────────────┘
```

---

## Arquitectura Utilizada

- Clean Architecture
- Domain Driven Design (DDD)
- Modular Monolith
- Repository Pattern
- Service Layer Pattern

---

# 🧙‍♂️ Roles del Sistema

## Administración

- Director
- Subdirector

---

## Académicos

- Profesor
- Jefe de Casa

---

## Estudiantes

- Estudiante
- Prefecto
- Premio Anual

---

## Operativos

- Bibliotecario
- Conserje
- Enfermero

---

## Deportivos

- Capitán de Quidditch
- Jugador de Quidditch

---

# ⚡ Módulos

## Académicos

- Gestión de Materias
- Gestión de Clases
- Gestión de Calificaciones
- TIMO
- ÉXTASIS

---

## Estudiantiles

- Gestión de Estudiantes
- Casas
- Puntos de Casa
- Sala Común

---

## Institucionales

- Admisiones
- Cartas de Aceptación
- Eventos
- Reportes

---

## Operativos

- Biblioteca
- Lechuzas
- Enfermería
- Conserjería

---

## Deportivos

- Quidditch
- Copa de Quidditch

---

# 🦉 Módulos Destacados

## Owl Post

Sistema interno de comunicación basado en lechuzas.

Permite:

- Envío de mensajes
- Cartas institucionales
- Cartas familiares
- Alertas académicas

---

## TIMO

### Títulos Indispensables de Magia Ordinaria

Exámenes presentados por estudiantes de quinto año.

Escala:

| Nota | Descripción |
|--------|--------|
| S | Sobresaliente |
| EE | Excede Expectativas |
| A | Aceptable |
| I | Insatisfactorio |
| D | Desagradable |
| T | Troll |

---

## ÉXTASIS

### Exámenes Terribles de Alta Sabiduría e Invocaciones Secretas

Exámenes avanzados de séptimo año.

Determinan:

- Acceso a profesiones mágicas.
- Elegibilidad académica.
- Certificación profesional.

---

# 🎨 Experiencia de Usuario

La interfaz estará inspirada en:

- El Gran Comedor
- La Biblioteca
- El Ministerio de Magia
- Las Salas Comunes
- Los pergaminos académicos

---

## Paletas de Color

### Gryffindor

```css
#740001
#D3A625
```

### Ravenclaw

```css
#0E1A40
#946B2D
```

### Hufflepuff

```css
#FFDB00
#000000
```

### Slytherin

```css
#1A472A
#AAAAAA
```

---

# 🗂 Estructura del Proyecto

```text
hogwarts/
│
├── core/
├── accounts/
├── students/
├── professors/
├── houses/
├── academics/
├── owls/
├── newts/
├── library/
├── owl_post/
├── admissions/
├── discipline/
├── concierge/
├── hospital_wing/
├── quidditch/
├── events/
├── awards/
├── reports/
├── dashboard/
└── notifications/
```

---

# 🚀 Instalación

## Clonar el repositorio

```bash
git clone https://github.com/usuario/hogwarts-hims.git

cd hogwarts-hims
```

---

## Crear entorno virtual

```bash
python -m venv .venv
```

Linux/Mac:

```bash
source .venv/bin/activate
```

Windows:

```powershell
.venv\Scripts\activate
```

---

## Instalar dependencias

```bash
pip install -r requirements.txt
```

---

## Ejecutar migraciones

```bash
python manage.py migrate
```

---

## Crear superusuario

```bash
python manage.py createsuperuser
```

---

## Ejecutar servidor

```bash
python manage.py runserver
```

---

# 🧪 Pruebas

Ejecutar pruebas:

```bash
pytest
```

Cobertura:

```bash
pytest --cov
```

---

# 📚 Documentación

La documentación del proyecto se encuentra en:

```text
docs/
├── architecture/
├── domain/
├── functional/
├── ux/
├── ui/
├── api/
└── diagrams/
```

---

# 🎓 Uso Académico

Este proyecto ha sido diseñado como laboratorio práctico para el curso:

## Técnicas Avanzadas de Programación

Universidad de San Buenaventura

Temas abordados:

- Arquitectura de Software
- Diseño de Dominio
- Desarrollo Web
- Seguridad
- UX/UI
- Patrones
- Testing
- DevOps

---

# 🤝 Contribución

Flujo de trabajones académicos.

Todo el contenido relacionado con el universo Harry Potter pertenece a sus respectivos propietarios intelectuales.

Este proyecto es exclusivamente educativo y no tiene fines comerciales.

---

<div align="center">

⚡ "Hogwarts will always be there to welcome you home."

Desarrollado para el curso de Técnicas Avanzadas de Programación - USB

</div>
