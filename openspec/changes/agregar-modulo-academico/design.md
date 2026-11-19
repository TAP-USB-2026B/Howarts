## Context

Ver `proposal.md` (Why), `Context/modulos/academico/1-requerimientos.md` (requerimientos) y `Context/modulos/academico/2-epicas-historias-usuario.md` (épicas e HU) para el análisis completo. Estado actual del código relevante para este diseño:

- Hay una sola app Django, `Howarts_app`, con `models/` (un modelo por archivo, hoy solo `StudentProfile`: usuario + casa) y `controllers/` (solo un placeholder). Las vistas reales están en `views.py`.
- Los roles son grupos de Django; `ROLE_DATA` en `views.py` define el menú de cada grupo. Los menús ya nombran "Materias" (director, subdirector, profesor) y "Mis materias", "Mi horario" y "Calificaciones" (estudiante), sin páginas reales detrás.
- `StudentProfile` tiene `user` y `house`. **No tiene año académico**, no existe un perfil de profesor y no existe la casa asignada al jefe de casa. Los tres los entrega el módulo 2 (*Estudiantes y profesores*); ver **Dependencias abiertas**.
- `settings.py`: SQLite en desarrollo, `USE_TZ = True`, `TIME_ZONE = 'UTC'`. PostgreSQL llega desde la rama `devops`.
- Plantillas con `base.html` (AdminLTE 4) y tema por casa del estudiante. `Context/especificacion.md` §7 define el layout académico (profesores y jefes de casa) y el estudiantil (estudiantes y prefectos).
- La escala de calificaciones S, EE, A, I, D, T con sus equivalentes numéricos está definida en `Context/especificacion.md` §10.

## Goals / Non-Goals

**Goals:**
- Implementar las siete capacidades de `specs/academico/` como una app aislada que se integre a `devops` tocando solo el registro de la app, las URLs y los enlaces del menú.
- Que el aislamiento de información ajena (RNF-ACA-01) se garantice en el servidor con un único punto de decisión de permisos, probado por rol.
- Que la conversión a la escala mágica (RNF-ACA-02) viva en un solo lugar y sea la única fuente de verdad del módulo.
- Que promedios, porcentajes de asistencia e historial se calculen siempre desde los datos persistidos.
- Que el registro de asistencia y de notas de una lista de clase completa sea una sola operación por lotes (RNF-ACA-09).

**Non-Goals:**
- Exámenes TIMO y ÉXTASIS (módulo 4): aquí solo se expone el historial que ese módulo consume.
- Notificaciones por lechuza (módulo 10): solo se deja el punto de integración.
- API REST pública: el módulo se consume con vistas server-side.
- Gráficas y analítica agregada (módulo 12).
- Cambiar `TIME_ZONE`, el login o los grupos existentes.

## Decisions

### D1. App Django nueva `academics`
Se crea la app `academics`, nombre tomado de `Context/especificacion.md` §20, con sus propias carpetas `models/`, `controllers/`, `services/`, `templates/academics/`, `urls.py`, `migrations/` y `tests/`.
- *Alternativa*: meter los modelos en `Howarts_app/models/`. Se descarta porque mezclaría las migraciones de varios módulos en la misma app y multiplicaría los conflictos al integrar ramas en paralelo.
- Se respeta la convención del proyecto: un modelo por archivo, clases en singular, exportadas en `models/__init__.py` (`models/README.md`), y controladores pequeños con `@login_required` (`controllers/README.md`).

### D2. Escala de calificaciones en un único servicio
`services/escala.py` concentra la conversión: `a_escala(nota_numerica)` devuelve S/EE/A/I/D/T según los cortes de `Context/especificacion.md` §10 (95, 85, 70, 60, 40) y `aprueba(nota)` devuelve verdadero desde A (70). El campo `nota_escala` se guarda derivado al persistir para poder filtrar y reportar sin recalcular, pero el cálculo nunca se duplica en vistas ni plantillas.
- *Alternativa*: guardar solo la letra. Se descarta porque el promedio ponderado necesita el valor numérico.
- *Alternativa*: calcular la letra en la plantilla. Se descarta: rompe RNF-ACA-02.

### D3. Modelo de datos: la matrícula como eje
`Matricula` (estudiante × curso) es el punto al que se cuelgan asistencia, calificaciones y nota final. Así, retirar un estudiante no borra su historial y las consultas por estudiante o por curso son simétricas.
- `Curso`: `UniqueConstraint(materia, anio_academico, periodo)`.
- `Matricula`: `UniqueConstraint(curso, student_profile)`.
- `RegistroAsistencia`: `UniqueConstraint(sesion_clase, matricula)`.
- `Calificacion`: `UniqueConstraint(actividad, matricula)` con `CheckConstraint(0 <= nota_numerica <= 100)`.
- `NotaFinalCurso`: `OneToOneField` con `Matricula`.
- `ActividadEvaluativa`: `CheckConstraint(0 < peso <= 100)`; el total por curso se valida en el servicio.
- Trece modelos, uno por archivo, nombres en singular, todos heredando de un abstracto `RegistroAcademico` con `creado_por`, `creado_en` y `actualizado_en`.

### D4. Permisos centralizados en un servicio
Un único módulo `academics/services/permisos.py` traduce la matriz de roles a funciones: `es_docente_de(usuario, curso)`, `puede_gestionar_oferta(usuario)`, `puede_ver_matricula(usuario, matricula)`, `filtrar_cursos_visibles(usuario, qs)`, `casa_de_jefe(usuario)`. Las vistas llaman al servicio y lanzan `PermissionDenied` (403) si falla.
- *Alternativa*: permisos de modelo de Django. Se descarta como mecanismo principal porque las reglas son por fila (solo mis cursos, solo mis notas, solo mi casa).

### D5. Validación de choques de horario en un servicio con consulta de solapamiento
`services/horario.py::validar_bloque(curso, dia, hora_inicio, hora_fin, aula)` ejecuta una sola consulta de solapamiento (`hora_inicio < otro.hora_fin AND hora_fin > otro.hora_inicio`) filtrada por aula, por docente y por año académico, y devuelve el conflicto concreto para mostrarlo en el formulario.
- *Alternativa*: `UniqueConstraint` sobre (aula, día, hora). Se descarta porque no detecta solapamientos parciales, solo coincidencias exactas.
- El choque por año académico solo se evalúa entre cursos obligatorios del mismo año, porque las optativas no las toman todos los estudiantes del año.

### D6. Registro masivo con `bulk_create` y `bulk_update`
Las listas de clase (asistencia y notas) se guardan con un formset y se persisten con `bulk_create` / `bulk_update` en una transacción. Las consultas de lectura usan `select_related('matricula__student_profile__user')` para evitar N+1 (RNF-ACA-09).

### D7. Notas finales inmutables con anotaciones de corrección
No hay borrado de `NotaFinalCurso` cerrada. Las correcciones se guardan como `AnotacionCorreccion` (valor anterior, valor nuevo, motivo, autor, fecha) y el boletín muestra el valor vigente más la existencia de la corrección. En el admin se deshabilita `has_delete_permission` para notas finales e historial. La misma mecánica aplica a las correcciones de asistencia fuera de plazo (RF-ACA-13).

### D8. Periodo académico como interruptor de escritura
`PeriodoAcademico.estado` (abierto/cerrado) es la única puerta de escritura del módulo: los servicios de calificación, asistencia y matrícula rechazan cualquier operación sobre un periodo cerrado. Así se cumple RNF-ACA-05 sin replicar la condición en cada vista.

### D9. Historial académico derivado, no duplicado
`HistorialAcademico` guarda solo los agregados por año (promedio anual y estado); el detalle por materia se lee de `NotaFinalCurso` a través de las matrículas de ese periodo. Se recalcula cuando se cierra una nota final y cuando se cierra el periodo.
- *Alternativa*: copiar cada nota al historial. Se descarta: duplica datos y abre la puerta a que historial y curso se contradigan.

### D10. Puntos de integración aislados en servicios
- `services/notificaciones.py::notificar(evento, destinatarios, datos)` existe pero no hace nada hasta que el módulo 10 esté disponible. Se invoca al publicar calificaciones y al cambiar un bloque de horario (RF-ACA-24).
- `services/historial.py::notas_finales(student_profile, materia=None)` es el único punto de consulta que el módulo 4 usa para el prerrequisito TIMO (RF-ACA-23). Es de solo lectura.
- El aula se modela como texto libre; cuando el módulo 9 entregue el catálogo de instalaciones, se sustituye el campo por una FK sin tocar la lógica de validación de choques (queda detrás de `services/horario.py`).

### D11. Contrato con el módulo 2 aislado en un punto
Lo que el módulo necesita de *Estudiantes y profesores* (ver **Dependencias abiertas**) se consume solo desde `services/permisos.py` y `services/matricula.py`, mediante `anio_de_estudiante(student_profile)`, `es_docente(usuario)` y `casa_de_jefe(usuario)`. Mientras el módulo 2 no las respalde, las vistas que dependen de ellas no se publican y sus tareas quedan abiertas en el grupo 12 de `tasks.md`.

## Dependencias abiertas

Dependencias del módulo **Estudiantes y profesores** (módulo 2, rama `feature/estudiantes-profesores`).

| ID | Qué se necesita del módulo 2 (contrato) | Requisitos afectados | Tareas afectadas | Estado |
|---|---|---|---|---|
| DEP-ACA-01 | Año académico del estudiante (1 a 7): dado un `StudentProfile`, obtener y actualizar el año que cursa. | `academico/cursos-docentes` → "Matrícula automática en materias obligatorias" y "Elección de optativas desde Tercer Año"; `academico/plan-siete-anios` → "Promoción al año siguiente" | 12.1, 12.2, 12.5 | Abierta |
| DEP-ACA-02 | Perfil docente: dado un usuario del grupo `profesor`, saber que es docente y qué materias puede impartir. | `academico/cursos-docentes` → "Docente responsable único por curso" | 12.3, 12.5 | Abierta |
| DEP-ACA-03 | Casa asignada a cada jefe de casa: dado un usuario del grupo `jefe_casa`, obtener la casa que dirige. | `academico/plan-siete-anios` → "Seguimiento del rendimiento por casa" | 12.4, 12.5 | Abierta |

Una dependencia se cierra cuando el módulo 2 está integrado en `devops` con ese contrato. Entonces se completan sus tareas del grupo 12 de `tasks.md` y se quita la marca "Dependencia abierta" del requisito.

## Risks / Trade-offs

- [El módulo 2 no entrega a tiempo el año académico y el perfil docente] → Los requisitos afectados quedan abiertos y fuera del primer PR. El resto del módulo (materias, cursos con docente elegido a mano, horarios, asistencia y calificaciones) funciona solo, y el contrato está aislado en `services/permisos.py` y `services/matricula.py` (D11).
- [Reglas de negocio sin confirmar: número de optativas por periodo, nota mínima de aprobación, trimestres vs. periodo anual] → Se parametrizan en `settings` del módulo con los valores de `Context/especificacion.md` (aprobación desde A = 70) y se listan en **Open Questions**; cambiarlas no exige migración de datos.
- [La validación de choques de horario es costosa si se evalúa en cada guardado del formulario] → Una sola consulta de solapamiento por bloque, con índices en (aula, dia) y (curso, dia); el horario del colegio es pequeño.
- [Doble fuente de verdad entre `nota_numerica` y `nota_escala`] → La letra se deriva siempre en `services/escala.py` al persistir (D2) y hay una prueba que recorre los cortes de la escala; la plantilla nunca convierte.
- [Conflictos al integrar con otras ramas por cambios en `settings.py`, `urls.py` y `views.py`] → Cambios mínimos y de una línea (registrar la app, `include`, enlaces del menú); rebase con `devops` antes del PR.
- [El módulo 4 (TIMO/ÉXTASIS) depende de este módulo y va en paralelo] → El contrato de salida es una sola función de solo lectura (`services/historial.py::notas_finales`), acordada antes de crear migraciones.

## Migration Plan

1. Crear la app `academics`, registrarla en `INSTALLED_APPS` e incluir `academics.urls` bajo `/academico/`.
2. `makemigrations academics` genera la migración inicial (solo tablas nuevas, sin tocar las existentes).
3. `migrate` en local; `seed_academico` para datos de ejemplo (periodo vigente, las doce materias, cursos de Primer a Tercer Año con docente, horario, sesiones, actividades y notas de muestra).
4. Apuntar los enlaces existentes del menú en `ROLE_DATA` ("Materias", "Mis materias", "Mi horario", "Calificaciones") a las rutas reales del módulo.
5. PR `feature/academico` → `devops` con migraciones, pruebas y README del módulo.
- **Rollback**: `migrate academics zero` y quitar la app de `INSTALLED_APPS`/`urls.py`; no hay cambios de esquema en otras apps.

## Open Questions

- ¿Cuántas optativas puede tomar un estudiante por periodo desde Tercer Año?
- ¿El periodo académico se divide en trimestres o es un único periodo anual de septiembre a junio?
- ¿La nota mínima de aprobación es A (70) o se admite I (60) con recuperación?
- ¿Un estudiante con una obligatoria reprobada repite el año completo o solo la materia?
- ¿Cuál es el plazo para corregir asistencia sin justificación: 24 o 48 horas?
- ¿El aula debe venir del catálogo de instalaciones del módulo 9 o se queda como texto libre?
