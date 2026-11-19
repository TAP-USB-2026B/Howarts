## Why

SIG-Hogwarts no tiene hoy ningún registro deportivo: el Campo de Quidditch de Hogwarts no tiene equipos formales, los partidos no se programan ni se registran, y la Copa de Quidditch no existe en el sistema. Los Capitanes no pueden gestionar sus plantillas, los Jefes de Casa no pueden programar partidos y los estudiantes no tienen dónde consultar el calendario o la tabla de posiciones. El módulo 7 está en la Fase 1 del MVP (`Context/especificacion.md` §21) y su análisis está hecho en `Context/modulos/quidditch/1-requerimientos.md` (requerimientos) y `Context/modulos/quidditch/2-epicas-historias-usuario.md` (épicas e historias de usuario); este cambio lo convierte en especificaciones verificables antes de programar.

## What Changes

- Gestión de equipos por casa con plantilla de jugadores, posiciones y Capitán; solo estudiantes de la misma casa pueden inscribirse (EP-QUI-01; RF-QUI-01 a 05, RNF-QUI-01).
- Programación y registro de sesiones de entrenamiento por el Capitán, con confirmación y registro real de asistencia (EP-QUI-02; RF-QUI-06, RF-QUI-07).
- Calendario de partidos entre equipos con estados programado → en_juego → finalizado o cancelado; solo Jefe de Casa y Director los crean (EP-QUI-03; RF-QUI-08, RF-QUI-09).
- Registro de resultados con cálculo automático de puntos (gol = 10 pts, Snitch = 150 pts) y estadísticas por jugador (EP-QUI-03, EP-QUI-04; RF-QUI-10, RF-QUI-11).
- Tabla de posiciones de la Copa de Quidditch calculada desde los datos persistidos: victorias, derrotas, puntos a favor y en contra (EP-QUI-04; RF-QUI-12, RNF-QUI-04).
- Consulta pública del calendario, resultados y tabla de posiciones para todos los usuarios autenticados (RF-QUI-13).
- Control de acceso por rol con los grupos existentes de `ROLE_DATA`, con el Capitán como atributo de un jugador y sin crear grupos nuevos de Django (§3; RNF-QUI-02, RNF-QUI-03).
- Sin cambios incompatibles (**no BREAKING**): no se modifica el login, los grupos ni `StudentProfile`.

## Capabilities

### New Capabilities

- `quidditch/equipos-plantilla`: equipo por casa, inscripción de jugadores, posiciones, designación y cambio del Capitán.
- `quidditch/entrenamientos`: programación de sesiones de entrenamiento, confirmación de asistencia y registro real de asistencia.
- `quidditch/partidos`: calendario de partidos, ciclo de estados, registro de resultados y cálculo de puntos.
- `quidditch/estadisticas`: estadísticas individuales por jugador (goles, Snitch, partidos) calculadas desde resultados reales.
- `quidditch/copa-quidditch`: tabla de posiciones de la Copa de Quidditch, actualizada automáticamente al registrar un resultado.
- `quidditch/control-acceso`: matriz de permisos por rol, restricción de inscripción por casa y trazabilidad de autor y fechas.

### Modified Capabilities

<!-- Ninguna: es la primera especificación del módulo de Quidditch en OpenSpec. -->

## Impact

- **Código**: nueva app Django `quidditch` (modelos, controladores, URLs, plantillas, pruebas y migraciones); registro en `INSTALLED_APPS` y en `urls.py`; enlaces del menú para los roles `director`, `jefe_casa` y `estudiante` en `ROLE_DATA` ("Quidditch").
- **Datos**: siete entidades nuevas (EquipoQuidditch, Jugador, Entrenamiento, AsistenciaEntrenamiento, Partido, ResultadoPartido, GolPartido) relacionadas con `StudentProfile` y el usuario de Django. Datos de ejemplo mediante comando de seed, nunca datos reales.
- **Dependencias abiertas**: el módulo depende de **Estudiantes y permisos** (módulo 2 *Estudiantes y profesores*, rama `feature/estudiantes-profesores`). Necesita la casa asignada a cada jefe de casa (DEP-QUI-01) para validar que el Jefe de Casa solo programa partidos de su equipo. Hay requisitos que quedan **abiertos** hasta que ese módulo los entregue. Ver `design.md` → Dependencias abiertas y el grupo 12 de `tasks.md`.
- **Otras integraciones**: módulo 10 (Eventos y comunicaciones) como punto de integración para notificaciones de partidos y entrenamientos; módulo 8 (Enfermería) puede consultar incapacidades vigentes de jugadores; módulo 12 (Dashboard) consume la tabla de posiciones y totales.
- **Integración**: rama `feature/quidditch` → PR a `devops`, orden de integración 5.
