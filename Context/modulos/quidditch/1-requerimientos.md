# Módulo 7 — Quidditch y actividades deportivas

> Requerimientos del módulo de Quidditch de SIG-Hogwarts.
> Inspirado en el deporte más popular del mundo mágico, jugado en el Campo de Quidditch de Hogwarts.

## 1. Ficha del módulo

| Campo | Valor |
|---|---|
| Rama | `feature/quidditch` (creada desde `devops`) |
| PR destino | `devops` |
| Responsable principal (P) | Im-Samuel |
| Colaborador (C) | Jhonwawe |
| Dependencias | Estudiantes (`StudentProfile`) y permisos existentes (grupos de Django, `ROLE_DATA`) |
| Orden de integración | 5 (en paralelo con Biblioteca, Enfermería, Conserjería y Admisiones) |
| Fase del MVP | Fase 1 (`Context/especificacion.md` §21) |
| App Django sugerida | `quidditch` (`Context/especificacion.md` §20) |

Fuentes: `Context/modulos.md` §7, `Context/especificacion.md` §17 y §19, `Context/entorno.md` §11, el código actual (`views.py`, `models/student.py`).

## 2. Alcance

### Incluye

- Equipos de Quidditch por casa (Gryffindor, Hufflepuff, Ravenclaw, Slytherin).
- Gestión de la plantilla: inscripción de jugadores, posiciones y designación del Capitán.
- Programación y registro de sesiones de entrenamiento.
- Calendario de partidos, registro de resultados y puntuación.
- Estadísticas por jugador y por equipo.
- Tabla de posiciones de la Copa de Quidditch.

### No incluye

- Autenticación o un nuevo sistema de roles: se reutiliza el login y los grupos actuales.
- Integración con el sistema de puntos de la Copa de las Casas (módulo 5): el Quidditch tiene su propia copa; los puntos de conducta son independientes.
- Notificaciones por lechuza: las da el módulo 10 (Eventos y comunicaciones). Aquí solo se deja el punto de integración.
- Transmisión en vivo ni streaming de partidos.

## 3. Roles y permisos

Se usan los grupos ya definidos en `ROLE_DATA`. El Capitán no es un grupo de Django nuevo: es un jugador marcado como `is_captain = True` dentro de la plantilla de su equipo.

| Rol (grupo) | Puede hacer |
|---|---|
| `director` | Consultar todo, programar partidos, asignar árbitros, ver reportes. |
| `jefe_casa` | Ver y gestionar el equipo de su casa, programar partidos de su equipo, confirmar el Capitán de su casa. |
| Capitán (`estudiante` con `is_captain=True`) | Gestionar la plantilla de su equipo (inscribir/dar de baja jugadores, asignar posiciones), programar y registrar entrenamientos. |
| `estudiante` | Ver el calendario, resultados, estadísticas, tabla de posiciones y los datos de su equipo. Solicitar unirse a un equipo (si hay cupo). |
| Resto (`subdirector`, `profesor`, `prefecto`, `bibliotecario`, `conserje`, `enfermero`) | Solo consulta: calendario, resultados y tabla de posiciones. |

Regla general: solo el Capitán gestiona la plantilla y los entrenamientos de su equipo; solo el Jefe de Casa y el Director programan partidos oficiales. Todos los usuarios autenticados pueden ver el calendario y la tabla de posiciones.

## 4. Requerimientos funcionales

| ID | Requerimiento | Prioridad |
|---|---|---|
| RF-QUI-01 | El sistema gestiona exactamente un equipo de Quidditch por cada casa. | Alta |
| RF-QUI-02 | Cada equipo tiene exactamente un Capitán, que debe ser un estudiante activo de la misma casa. | Alta |
| RF-QUI-03 | El Capitán puede inscribir estudiantes de su casa en el equipo y darlos de baja. | Alta |
| RF-QUI-04 | Cada jugador ocupa una posición: Buscador (máx. 1), Guardián (máx. 1), Golpeador (máx. 2) o Cazador (máx. 3). | Alta |
| RF-QUI-05 | El Capitán puede designar a otro jugador de la plantilla como nuevo Capitán, con confirmación del Jefe de Casa. | Media |
| RF-QUI-06 | El Capitán puede programar sesiones de entrenamiento con fecha, hora y lugar, y registrar la asistencia posterior. | Media |
| RF-QUI-07 | Los jugadores pueden confirmar o declinar su asistencia a un entrenamiento. | Baja |
| RF-QUI-08 | El Jefe de Casa y el Director pueden programar partidos entre dos equipos con fecha, hora, lugar y árbitro. | Alta |
| RF-QUI-09 | Un partido pasa por los estados: programado → en_juego → finalizado, o cancelado. | Alta |
| RF-QUI-10 | Al registrar el resultado de un partido se anotan los goles de cada equipo y si se capturó la Snitch (y quién la capturó). Los puntos se calculan automáticamente: gol = 10 pts, Snitch = 150 pts. | Alta |
| RF-QUI-11 | El sistema registra estadísticas de cada jugador: goles marcados, capturas de Snitch y partidos jugados. | Media |
| RF-QUI-12 | El sistema mantiene una tabla de posiciones de la Copa de Quidditch calculada desde los resultados persistidos: victorias, derrotas, puntos a favor y en contra. | Alta |
| RF-QUI-13 | Cualquier usuario autenticado puede consultar el calendario de partidos, los resultados y la tabla de posiciones. | Alta |
| RF-QUI-14 | La enfermería puede consultar si un jugador tiene incapacidad vigente (punto de integración con el módulo 8). | Baja |

## 5. Requerimientos no funcionales

| ID | Requerimiento |
|---|---|
| RNF-QUI-01 | **Restricción por casa**: solo estudiantes de la misma casa del equipo pueden inscribirse en él; el sistema valida en el servidor, no solo en el formulario. |
| RNF-QUI-02 | **Gestión exclusiva del Capitán**: solo el Capitán del equipo puede modificar la plantilla y los entrenamientos de ese equipo; cualquier otro rol recibe 403. |
| RNF-QUI-03 | **Partidos administrados por rol**: solo el Jefe de Casa (de uno de los equipos participantes) y el Director pueden crear y editar partidos oficiales. |
| RNF-QUI-04 | **Estadísticas desde datos reales**: la tabla de posiciones y las estadísticas se calculan desde los registros de partidos y resultados persistidos; no hay datos ficticios en producción. |
| RNF-QUI-05 | **Pruebas**: hay pruebas automáticas de control de acceso (cada rol hace solo lo que le corresponde), de restricción por casa y de cálculo de puntos. |
| RNF-QUI-06 | **Interfaz**: se usa el layout existente (`base.html`, AdminLTE 4) y el tema de casa del estudiante; textos en español; formularios accesibles con etiquetas. |
| RNF-QUI-07 | **Responsive**: las vistas funcionan en móvil. |

## 6. Modelo de datos propuesto

Propuesta inicial; se ajusta al implementar.

| Entidad | Campos principales | Relaciones |
|---|---|---|
| `EquipoQuidditch` | casa (gryffindor/hufflepuff/ravenclaw/slytherin), temporada, activo | — |
| `Jugador` | posicion (buscador/guardian/golpeador/cazador), is_captain, activo, fecha_ingreso | N a 1 con `StudentProfile`; N a 1 con `EquipoQuidditch` |
| `Entrenamiento` | fecha, hora, lugar, notas, cancelado | N a 1 con `EquipoQuidditch`; creado_por |
| `AsistenciaEntrenamiento` | confirmada, asistio | N a 1 con `Jugador`; N a 1 con `Entrenamiento` |
| `Partido` | temporada, fecha, hora, lugar, arbitro, estado (programado/en_juego/finalizado/cancelado) | N a 1 con `EquipoQuidditch` (local); N a 1 con `EquipoQuidditch` (visitante); creado_por |
| `ResultadoPartido` | goles_local, goles_visitante, snitch_capturada, equipo_snitch, puntos_local, puntos_visitante | 1 a 1 con `Partido` |
| `GolPartido` | minuto (opcional), notas | N a 1 con `Partido`; N a 1 con `Jugador` (anotador); N a 1 con `EquipoQuidditch` |

Todas las entidades llevan `creado_por`, `creado_en` y `actualizado_en`. Siguiendo `models/README.md`, cada modelo va en su propio archivo.

## 7. Dependencias e integración

| Módulo | Relación |
|---|---|
| 2. Estudiantes y profesores | Usa `StudentProfile` (casa del estudiante) para validar inscripciones. Necesita la casa asignada al Jefe de Casa para validar que solo gestiona partidos de su casa (DEP-QUI-01). |
| 8. Enfermería y atención médica | Punto de integración: la enfermería puede consultar si un jugador tiene incapacidad vigente (RF-QUI-14). Los accidentes de Quidditch se registran en enfermería con tipo "accidente de Quidditch". |
| 10. Eventos y comunicaciones | Punto de integración futuro: notificar a los jugadores cuando se programa o cancela un partido o entrenamiento. |
| 12. Dashboard y reportes | Consume la tabla de posiciones y los totales estadísticos; nunca datos clínicos. |

## 8. Preguntas abiertas

1. ¿La Copa de Quidditch tiene temporadas anuales? ¿Debe el sistema manejar varias temporadas simultáneamente?
2. ¿El árbitro de un partido debe ser un usuario del sistema o solo un nombre libre?
3. ¿Los puntos de la Copa de Quidditch afectan de alguna forma la Copa de las Casas (módulo 5)?
4. ¿Hay un límite máximo de jugadores por equipo (típicamente 7 en la saga)?
