## Context

Ver `proposal.md` (Why), `Context/modulos/quidditch/1-requerimientos.md` (requerimientos) y `Context/modulos/quidditch/2-epicas-historias-usuario.md` (épicas e HU) para el análisis completo. Estado actual del código relevante para este diseño:

- Hay una sola app Django, `Howarts_app`, con `models/` (un modelo por archivo, hoy solo `StudentProfile`: usuario + casa) y `controllers/` (solo un placeholder). Las vistas reales están en `views.py`.
- Los roles son grupos de Django; `ROLE_DATA` en `views.py` define el menú de cada grupo. Los roles `director`, `jefe_casa` y `estudiante` ya tienen "Quidditch" en su menú sin páginas reales detrás.
- `settings.py`: SQLite en desarrollo, `USE_TZ = True`, `TIME_ZONE = 'UTC'`. PostgreSQL llega desde la rama `devops`.
- Plantillas con `base.html` (AdminLTE 4) y tema por casa del estudiante.
- `StudentProfile` tiene campo `house` (gryffindor/hufflepuff/ravenclaw/slytherin).
- No existe la casa asignada al jefe de casa. La entrega el módulo 2 (*Estudiantes y permisos*); ver **Dependencias abiertas**.

## Goals / Non-Goals

**Goals:**
- Implementar las seis capacidades de `specs/quidditch/` como una app aislada que se integre a `devops` sin tocar el código de otros módulos más allá del registro de la app, las URLs y el menú.
- Que la restricción por casa (RNF-QUI-01) y la gestión exclusiva del Capitán (RNF-QUI-02) se garanticen en el servidor con un único punto de decisión de permisos, probado por rol.
- Que la tabla de posiciones y las estadísticas se calculen siempre desde los datos persistidos (nunca hardcoded).

**Non-Goals:**
- Notificaciones por lechuza (módulo 10): solo se deja el punto de integración.
- API REST pública: el módulo se consume con vistas server-side.
- Cambiar `TIME_ZONE`, el login o los grupos existentes.
- Transmisión en vivo ni streaming de partidos.

## Decisions

### D1. App Django nueva `quidditch`
Se crea la app `quidditch`, nombre sugerido en `Context/especificacion.md` §20, con sus propias carpetas `models/`, `controllers/`, `services/`, `templates/quidditch/`, `urls.py`, `migrations/` y `tests/`.
- *Alternativa*: meter los modelos en `Howarts_app/models/`. Se descarta porque mezclaría migraciones de varios módulos en la misma app y multiplicaría los conflictos al integrar ramas en paralelo (orden de integración 5, junto con Biblioteca, Enfermería, Conserjería y Admisiones).
- Se respeta la convención del proyecto: un modelo por archivo, clases en singular, exportadas en `models/__init__.py` (`models/README.md`), y controladores pequeños con `@login_required` (`controllers/README.md`).

### D2. Capitán como atributo, no como grupo de Django
El Capitán no es un nuevo grupo de Django: es un `Jugador` con `is_captain = True`. Hay exactamente un Capitán activo por equipo (restricción con `UniqueConstraint(condition=Q(is_captain=True, activo=True))`).
- *Alternativa*: crear el grupo `capitan_quidditch`. Se descarta porque un estudiante solo es Capitán de un equipo específico; el grupo no captura esa pertenencia y complicaría las reglas de acceso por equipo.
- El cambio de Capitán pasa por un servicio `services/equipo.py::proponer_capitan` que valida que el candidato sea jugador activo de la misma casa y requiere confirmación del Jefe de Casa.

### D3. Modelo de datos
Siete modelos, uno por archivo, con nombres en singular: `EquipoQuidditch`, `Jugador`, `Entrenamiento`, `AsistenciaEntrenamiento`, `Partido`, `ResultadoPartido`, `GolPartido`.
- `EquipoQuidditch`: un equipo por casa por temporada; `UniqueConstraint(casa, temporada)`.
- `Jugador`: `UniqueConstraint(condition=Q(activo=True), fields=['student_profile', 'equipo'])` para evitar duplicados activos.
- Restricciones de posición (máx. 1 Buscador, 1 Guardián, 2 Golpeadores, 3 Cazadores) validadas en el servicio y como `CheckConstraint` a nivel de base de datos con una expresión de conteo.
- `ResultadoPartido`: `OneToOneField` con `Partido`; los puntos se calculan con `F()` al guardar (`goles * 10 + snitch * 150`).
- Todas las entidades tienen `creado_por`, `creado_en` y `actualizado_en` heredados de un modelo abstracto `RegistroDeportivo`.

### D4. Permisos centralizados en un servicio
Un único módulo `quidditch/services/permisos.py` traduce la matriz de roles a funciones: `es_capitan_de(usuario, equipo)`, `puede_gestionar_partido(usuario, partido)`, `puede_ver_equipo(usuario)`, `filtrar_partidos_visibles(usuario, qs)`. Las vistas llaman al servicio y devuelven 403 con `PermissionDenied` si falla.
- *Alternativa*: permisos de modelo de Django. Se descarta como mecanismo principal porque las reglas son por fila (solo su equipo, solo su casa).

### D5. Tabla de posiciones calculada desde el ORM
La tabla de posiciones se genera con una query anotada (`annotate(victorias=Count(...), puntos_a_favor=Sum(...))`), sin tabla de posiciones separada ni caché. Para el módulo 12, la función `services/copa.py::tabla_posiciones(temporada)` devuelve solo los agregados.
- *Alternativa*: tabla de posiciones materializada. Se descarta: cuatro equipos no justifican la complejidad; la query es simple.

### D6. Resultados inmutables con anotaciones de corrección
No hay borrado de `ResultadoPartido`. Las correcciones se guardan como anotaciones (texto, autor, fecha) ligadas al partido. En el admin se deshabilita `has_delete_permission` para los resultados.

### D7. Validación de inscripción por casa en el servicio
`services/equipo.py::inscribir(capitan, estudiante, posicion)` valida que `estudiante.student_profile.house == equipo.casa` antes de crear el `Jugador`. El `CheckConstraint` correspondiente en la base de datos sirve como última barrera.

### D8. Punto de integración con módulo 10 (lechuzas)
`services/notificaciones.py::notificar(evento, equipo_o_jugador, datos)` existe pero no hace nada hasta que el módulo 10 esté disponible. Se invoca al programar un partido y al crear un entrenamiento.

### D9. Contrato con el módulo 2 aislado en un punto
Lo que el módulo necesita de *Estudiantes y permisos* (ver **Dependencias abiertas**) se consume solo desde `services/permisos.py`, mediante la función `casa_de_jefe(usuario)`. Mientras el módulo 2 no la respalde, las vistas que dependen de ella (programar partido validando la casa del Jefe de Casa) no se publican y sus tareas quedan abiertas.

## Dependencias abiertas

Dependencias del módulo **Estudiantes y permisos** (módulo 2 *Estudiantes y profesores*, rama `feature/estudiantes-profesores`).

| ID | Qué se necesita del módulo 2 (contrato) | Requisitos afectados | Tareas afectadas | Estado |
|---|---|---|---|---|
| DEP-QUI-01 | Casa asignada a cada jefe de casa: dado un usuario del grupo `jefe_casa`, obtener la casa que dirige. | `quidditch/partidos` → "Restricción de programación por casa del Jefe de Casa"; `quidditch/control-acceso` → "Jefe de Casa gestiona solo su equipo" | 12.1, 12.2, 12.3 | Abierta |

Una dependencia se cierra cuando el módulo 2 está integrado en `devops` con ese contrato. Entonces se completan sus tareas del grupo 12 de `tasks.md` y se quita la marca "Dependencia abierta" del requisito.

## Risks / Trade-offs

- [Validación de posiciones máximas no garantizada solo con SQL] → Se valida en el servicio antes de crear el `Jugador`; el `CheckConstraint` de base de datos actúa como última barrera y hay pruebas para cada caso límite.
- [El módulo 2 no entrega a tiempo la casa del jefe] → Los requisitos afectados quedan abiertos y fuera del primer PR. El resto del módulo funciona solo y el contrato está aislado en `services/permisos.py` (D9).
- [Conflictos al integrar con otras ramas por cambios en `settings.py`, `urls.py` y `views.py`] → Cambios mínimos y de una línea (registrar app, `include`, enlace del menú); rebase con `devops` antes del PR.
- [Tabla de posiciones lenta con muchos partidos] → Cuatro equipos y una temporada; la query agregada es suficientemente rápida. Indexar `Partido.temporada` y `ResultadoPartido.partido`.
- [Datos deportivos hardcoded en el dashboard actual (`standings` en `views.py`)] → El módulo 12 consumirá `services/copa.py::tabla_posiciones()`; `views.py` no se modifica aquí.

## Migration Plan

1. Crear la app `quidditch`, registrarla en `INSTALLED_APPS` e incluir `quidditch.urls` bajo `/quidditch/`.
2. `makemigrations quidditch` genera la migración inicial (solo tablas nuevas, sin tocar las existentes).
3. `migrate` en local; `seed_quidditch` para datos de ejemplo.
4. Actualizar el enlace "Quidditch" del menú en `ROLE_DATA` para director, jefe_casa y estudiante.
5. PR `feature/quidditch` → `devops` con migraciones, pruebas y README del módulo.
- **Rollback**: `migrate quidditch zero` y quitar la app de `INSTALLED_APPS`/`urls.py`; no hay cambios de esquema en otras apps.

## Open Questions

- ¿Los partidos tienen temporadas anuales o se gestionan como un único torneo?
- ¿El árbitro es un usuario del sistema o solo un nombre libre (texto)?
- ¿El tamaño máximo de la plantilla es 7 jugadores (como en la saga) o sin límite?
