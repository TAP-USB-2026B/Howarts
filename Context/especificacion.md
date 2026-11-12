# Sistema Integral de Gestión de Hogwarts (SIG-Hogwarts)

## Documento de Diseño Funcional y Arquitectónico

Versión: 1.0

---

# 1. Introducción

SIG-Hogwarts es una plataforma web desarrollada para administrar las operaciones académicas, administrativas, disciplinarias y deportivas del Colegio Hogwarts de Magia y Hechicería.

El sistema busca representar fielmente la organización descrita en los libros de Harry Potter, complementándola con herramientas modernas de gestión, análisis y seguimiento.

La aplicación será desarrollada utilizando:

- Python 3.13+
- Django 5+
- PostgreSQL
- AdminLTE 4 personalizado
- HTMX
- Bootstrap 5
- Chart.js
- Redis
- Celery

Arquitectura:

- DDD (Domain Driven Design)
- Clean Architecture
- Modular Monolith

---

# 2. Objetivos

## Objetivo General

Centralizar la gestión académica, administrativa y estudiantil de Hogwarts en una plataforma única.

## Objetivos Específicos

- Gestionar estudiantes y profesores.
- Administrar las casas.
- Administrar el sistema de puntos.
- Gestionar exámenes TIMO y ÉXTASIS.
- Gestionar biblioteca y sección restringida.
- Gestionar Quidditch.
- Gestionar comunicaciones mediante lechuzas.
- Gestionar eventos y ceremonias.
- Mantener la experiencia visual alineada con los libros.

---

# 3. Portal Público

## Landing Page

Ruta:

```text
/
```

Objetivo:

Presentar el colegio al público.

---

## Secciones

### Hero Principal

- Imagen del castillo.
- Escudo de Hogwarts.
- Historia breve.

Botones:

- Explorar Hogwarts
- Admisiones
- Iniciar Sesión

---

### Historia del Colegio

Presentación de:

- Fundación
- Fundadores
- Historia general

---

### Casas

Presentación de:

- Gryffindor
- Hufflepuff
- Ravenclaw
- Slytherin

---

### Vida Académica

- Materias
- Biblioteca
- TIMO
- ÉXTASIS

---

### Deportes

- Quidditch
- Copa de las Casas

---

### Noticias

Últimos eventos institucionales.

---

### Pie de Página

- Contacto
- Ubicación
- Avisos legales

---

# 4. Sistema de Autenticación

## Acceso

Métodos:

- Usuario y contraseña
- Correo institucional

---

## Recuperación de Contraseña

Proceso:

1. Solicitud.
2. Verificación.
3. Generación de token.
4. Cambio de contraseña.

---

## Control de Acceso

Basado en:

RBAC (Role Based Access Control)

---

# 5. Roles

## Director

Control total del sistema.

---

## Subdirector

Administración académica.

---

## Profesor

Gestión académica y disciplinaria.

---

## Jefe de Casa

Administración de una casa específica.

---

## Prefecto

Registro y reporte disciplinario.

---

## Premio Anual

Representación estudiantil.

---

## Bibliotecario

Administración bibliotecaria.

---

## Conserje

Administración operativa y vigilancia.

---

## Enfermero

Gestión médica.

---

## Capitán de Quidditch

Administración deportiva.

---

## Jugador

Participación deportiva.

---

## Estudiante

Consulta y participación académica.

---

# 6. Diseño Visual

## Tema General

Inspirado en:

- Hogwarts
- Biblioteca
- Gran Comedor
- Ministerio de Magia

---

## Personalización de AdminLTE

Se desarrollará un tema propio:

```text
hogwarts-theme
```

---

## Tipografía

Títulos:

- Cinzel

Contenido:

- Inter

---

## Colores

### Gryffindor

- Granate
- Dorado

### Ravenclaw

- Azul Oscuro
- Bronce

### Hufflepuff

- Amarillo
- Negro

### Slytherin

- Verde
- Plata

---

# 7. Layouts

## Layout Público

Utilizado por:

- Landing
- Admisiones
- Login

---

## Layout Administrativo

Utilizado por:

- Director
- Subdirector

---

## Layout Académico

Utilizado por:

- Profesores
- Jefes de Casa

---

## Layout Estudiantil

Utilizado por:

- Estudiantes
- Prefectos
- Premio Anual

---

# 8. Módulos Principales

## Gestión de Estudiantes

Información:

- Datos personales
- Casa
- Año
- Varita
- Mascota
- Historial académico

---

## Gestión de Profesores

Información:

- Materias
- Casa asociada
- Clases asignadas

---

## Gestión de Casas

- Estudiantes
- Prefectos
- Jefe de Casa
- Historial de puntos

---

## Gestión de Puntos

Registro de:

- Profesor
- Motivo
- Cantidad
- Fecha

---

# 9. Sistema Académico

## Materias Obligatorias

- Transformaciones
- Encantamientos
- Herbología
- Pociones
- Astronomía
- Historia de la Magia
- Defensa Contra las Artes Oscuras

---

## Materias Optativas

- Aritmancia
- Runas Antiguas
- Estudios Muggles
- Adivinación
- Cuidado de Criaturas Mágicas

---

# 10. Sistema TIMO

## TIMO

Títulos Indispensables de Magia Ordinaria.

Equivalente a los O.W.L. del sistema británico mágico.

Se presentan al finalizar el Quinto Año.

---

## Objetivo

Determinar si un estudiante posee los conocimientos mínimos para continuar estudios avanzados.

Muchos profesores exigen una nota mínima TIMO para permitir el ingreso a materias avanzadas de Sexto y Séptimo Año.

Ejemplo:

Transformaciones Avanzadas puede requerir:

```text
EE o superior
```

---

## Estructura

Cada examen se compone normalmente de:

### Parte Teórica

- Conocimientos mágicos.
- Historia.
- Fundamentos.

### Parte Práctica

- Lanzamiento de hechizos.
- Elaboración de pociones.
- Aplicación real de habilidades.

---

## Escala de Calificaciones

### S - Sobresaliente

Nivel excepcional.

El estudiante demuestra dominio casi perfecto.

Equivalente:

```text
95 - 100
```

---

### EE - Excede Expectativas

Nivel muy alto.

Demuestra dominio avanzado.

Equivalente:

```text
85 - 94
```

---

### A - Aceptable

Aprueba satisfactoriamente.

Puede continuar algunos estudios avanzados.

Equivalente:

```text
70 - 84
```

---

### I - Insatisfactorio

No alcanza el nivel requerido.

Equivalente:

```text
60 - 69
```

---

### D - Desagradable

Desempeño deficiente.

Equivalente:

```text
40 - 59
```

---

### T - Troll

Fracaso total.

Nivel extremadamente bajo.

Equivalente:

```text
0 - 39
```

---

## Dashboard TIMO

Visualización:

- Ranking por casa.
- Promedios por materia.
- Distribución de calificaciones.
- Evolución histórica.

---

# 11. Sistema ÉXTASIS

## ÉXTASIS

Exámenes Terribles de Alta Sabiduría e Invocaciones Secretas.

Equivalente a los N.E.W.T.

Se presentan en Séptimo Año.

---

## Objetivo

Certificar que el estudiante ha completado satisfactoriamente la formación avanzada de Hogwarts.

Son requisito para las profesiones más prestigiosas del mundo mágico.

---

## Profesiones Relacionadas

### Auror

Normalmente requiere:

- Defensa Contra las Artes Oscuras
- Encantamientos
- Transformaciones

con notas muy altas.

---

### Sanador

Requiere:

- Pociones
- Herbología
- Defensa Contra las Artes Oscuras

---

### Profesor

Requiere dominio avanzado de su especialidad.

---

## Nivel de Exigencia

Los ÉXTASIS son significativamente más difíciles que los TIMO.

Evalúan:

- Conocimiento avanzado.
- Capacidad analítica.
- Resolución práctica.
- Aplicación en escenarios complejos.

---

## Calificaciones

Utilizan la misma escala:

- S
- EE
- A
- I
- D
- T

Sin embargo, la exigencia es considerablemente mayor.

---

## Certificación Profesional

El sistema generará:

- Certificados digitales.
- Historial académico.
- Recomendaciones profesionales.

---

## Dashboard ÉXTASIS

Indicadores:

- Tasa de aprobación.
- Ranking por casa.
- Materias más difíciles.
- Carreras recomendadas.

---

# 12. Biblioteca

## Catálogo

- Libros
- Manuscritos
- Investigación

---

## Sección Restringida

Requiere autorización.

---

## Préstamos

Estados:

- Disponible
- Prestado
- Reservado
- Vencido

---

# 13. Sistema de Lechuzas

Mensajería institucional interna.

---

## Tipos

- Académicas
- Administrativas
- Familiares
- Biblioteca
- Disciplina

---

## Funcionalidades

- Enviar
- Recibir
- Archivar
- Buscar

---

# 14. Sistema de Admisiones

## Aspirantes

Registro inicial.

---

## Carta de Admisión

Generación automática.

Inspirada en la carta oficial de Hogwarts.

---

## Seguimiento

Estados:

- Pendiente
- Enviada
- Aceptada
- Rechazada

---

# 15. Conserjería

Inspirado en Argus Filch.

---

## Funciones

- Vigilancia
- Objetos perdidos
- Reporte de incidentes
- Control de pasillos

---

# 16. Enfermería

Inspirado en Madame Pomfrey.

---

## Gestión Médica

- Tratamientos
- Hospitalizaciones
- Maldiciones
- Lesiones

---

# 17. Quidditch

## Equipos

- Gryffindor
- Hufflepuff
- Ravenclaw
- Slytherin

---

## Posiciones

- Buscador
- Guardián
- Golpeador
- Cazador

---

## Torneo

Copa de Quidditch.

---

## Estadísticas

- Goles
- Capturas de Snitch
- Partidos
- Victorias

---

# 18. Copa de las Casas

Visualización principal del colegio.

Representación:

- Rubíes
- Diamantes
- Zafiros
- Esmeraldas

Mostrados mediante relojes de arena digitales.

---

# 19. Reportes

## Académicos

- Rendimiento
- Materias
- TIMO
- ÉXTASIS

---

## Deportivos

- Quidditch

---

## Disciplina

- Castigos
- Puntos descontados

---

## Biblioteca

- Préstamos
- Sección restringida

---

# 20. Aplicaciones Django

```text
core
accounts
students
professors
houses
academics
owls
newts
library
owl_post
admissions
discipline
concierge
hospital_wing
quidditch
events
awards
reports
dashboard
notifications
```

---

# 21. MVP

Fase 1

✅ Login  
✅ Roles y permisos  
✅ Estudiantes  
✅ Profesores  
✅ Casas  
✅ Sistema de puntos  
✅ TIMO  
✅ ÉXTASIS  
✅ Biblioteca  
✅ Lechuzas  
✅ Admisiones  
✅ Quidditch  
✅ Dashboard principal

Fase 2

✅ Enfermería  
✅ Conserjería  
✅ Sala Común  
✅ Premios y reconocimientos  
✅ Eventos

Fase 3

✅ Analítica avanzada  
✅ Aplicación móvil  
✅ Integración IA  
✅ Recomendación profesional basada en ÉXTASIS