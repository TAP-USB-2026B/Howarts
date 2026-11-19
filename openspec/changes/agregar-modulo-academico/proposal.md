## Why

SIG-Hogwarts no tiene hoy ninguna gestión académica: las materias del colegio solo existen como texto en el menú de `ROLE_DATA` ("Materias", "Mis materias", "Mi horario", "Calificaciones"), sin páginas ni datos detrás. No hay cursos, no hay docentes asignados, no hay horario, no se registra asistencia y no se califica a nadie, por lo que el plan de siete años del colegio (`Context/entorno.md` §5) no está representado en el sistema. Sin este módulo, los profesores no pueden administrar sus cursos, los estudiantes no pueden consultar sus materias ni sus notas, y el módulo 4 (Exámenes TIMO y ÉXTASIS) no tiene de dónde leer el historial académico que necesita. El módulo 3 está en la Fase 1 del MVP (`Context/especificacion.md` §21) y su análisis está hecho en `Context/modulos/academico/1-requerimientos.md` (requerimientos) y `Context/modulos/academico/2-epicas-historias-usuario.md` (épicas e historias de usuario); este cambio lo convierte en especificaciones verificables antes de programar.

## What Changes

- Catálogo de materias obligatorias y optativas del plan de siete años, con los años en que se imparte cada una y optativas disponibles desde Tercer Año (EP-ACA-01; RF-ACA-01 a 03).
- Cursos por materia, año académico (1 a 7) y periodo escolar, con un docente responsable asignado por el Director o el Subdirector (EP-ACA-02; RF-ACA-04, RF-ACA-05).
- Matrícula automática en materias obligatorias y elección de optativas por el propio estudiante desde Tercer Año, sin duplicados ni exceso de carga (EP-ACA-02; RF-ACA-06, RF-ACA-07).
- Horario semanal por curso con día, bloque y aula, y validación de choques de aula, docente y año académico; horario consolidado para estudiante y profesor (EP-ACA-03; RF-ACA-08 a 10).
- Registro de asistencia por sesión de clase con estados presente, ausente, tarde y excusado, porcentaje acumulado y correcciones auditadas (EP-ACA-04; RF-ACA-11 a 13).
- Actividades evaluativas teóricas y prácticas con pesos que no exceden el 100 %, calificación numérica de 0 a 100 traducida a la escala mágica S, EE, A, I, D, T, nota final ponderada y cierre inmutable con anotaciones de corrección (EP-ACA-05; RF-ACA-14 a 19).
- Historial académico del plan de siete años, promoción de año con advertencia de obligatorias no aprobadas y seguimiento del rendimiento por casa para el Jefe de Casa (EP-ACA-06; RF-ACA-20 a 22).
- Control de acceso por rol con los grupos existentes de `ROLE_DATA`, sin crear grupos nuevos de Django: el profesor solo administra sus cursos y el estudiante solo lee sus propios registros (§3; RNF-ACA-01, RNF-ACA-03).
- Puntos de integración expuestos para el módulo 4 (historial de notas finales como prerrequisito TIMO) y el módulo 10 (notificación de publicación de notas y cambios de horario) (RF-ACA-23, RF-ACA-24).
- Sin cambios incompatibles (**no BREAKING**): no se modifica el login, los grupos ni `StudentProfile`.

## Capabilities

### New Capabilities

- `academico/materias`: catálogo de materias obligatorias y optativas, años del plan en que se imparten y desactivación sin pérdida de historial.
- `academico/cursos-docentes`: apertura de cursos por materia, año y periodo, asignación del docente responsable y matrícula de estudiantes.
- `academico/horarios`: bloques de clase por curso con aula y validación de choques; horario consolidado del estudiante y del profesor.
- `academico/asistencia`: sesiones de clase, registro de asistencia por estudiante, porcentaje acumulado y corrección auditada.
- `academico/calificaciones`: actividades evaluativas, notas en escala numérica y mágica, publicación, nota final ponderada y cierre inmutable.
- `academico/plan-siete-anios`: historial académico por año, promoción al año siguiente y seguimiento del rendimiento.
- `academico/control-acceso`: matriz de permisos por rol, aislamiento de la información ajena y trazabilidad de autor y fechas.

### Modified Capabilities

<!-- Ninguna: es la primera especificación del módulo académico en OpenSpec. -->

## Impact

- **Código**: nueva app Django `academics` (modelos, controladores, servicios, URLs, plantillas, pruebas y migraciones); registro en `INSTALLED_APPS` y en `urls.py`; los enlaces de menú existentes de `ROLE_DATA` ("Materias" para director, subdirector y profesor; "Mis materias", "Mi horario" y "Calificaciones" para estudiante) pasan a apuntar a páginas reales.
- **Datos**: trece entidades nuevas (Materia, PeriodoAcademico, Curso, Matricula, BloqueHorario, SesionHorario, SesionClase, RegistroAsistencia, ActividadEvaluativa, Calificacion, NotaFinalCurso, AnotacionCorreccion, HistorialAcademico) relacionadas con `StudentProfile` y el usuario de Django. Datos de ejemplo mediante comando de seed, nunca datos reales.
- **Dependencias abiertas**: el módulo depende de **Estudiantes y profesores** (módulo 2, rama `feature/estudiantes-profesores`) para el año académico del estudiante (DEP-ACA-01), el perfil docente (DEP-ACA-02) y la casa asignada al jefe de casa (DEP-ACA-03). Hay requisitos que quedan **abiertos** hasta que ese módulo los entregue. Ver `design.md` → Dependencias abiertas y el grupo 12 de `tasks.md`.
- **Otras integraciones**: el módulo 4 (Exámenes TIMO y ÉXTASIS) depende de este módulo y consume el historial de notas finales; el módulo 10 (Eventos y comunicaciones) es el punto de integración de notificaciones; el módulo 9 (Conserjería e instalaciones) podrá sustituir más adelante el aula de texto libre por el catálogo de instalaciones; el módulo 12 (Dashboard) consume promedios, distribución de calificaciones y porcentajes de asistencia.
- **Integración**: rama `feature/academico` → PR a `devops`, orden de integración 3.
