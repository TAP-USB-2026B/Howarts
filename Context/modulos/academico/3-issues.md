# Módulo 3 — Issues: Gestión académica

> Bloques de implementación derivados de las épicas y las historias de usuario. Cada issue apunta a sus tareas en [`openspec/changes/agregar-modulo-academico/tasks.md`](../../../openspec/changes/agregar-modulo-academico/tasks.md).
>
> Sugerencia de título al crear el issue en GitHub: `[academico] ISS-ACA-0X — <nombre>`; etiqueta `modulo:academico` y rama `feature/academico`.

## ISS-ACA-01 — Estructura de la app `academics` y escala de calificaciones

**Descripción:** crear la app Django `academics` con su estructura de carpetas, registrarla en el proyecto y dejar implementado el punto único de conversión a la escala mágica.

**Objetivo:** tener la base del módulo lista para recibir modelos y vistas, con la escala S–T como única fuente de verdad.

**Alcance:**
- Nueva app `academics` (`models/`, `controllers/`, `services/`, `templates/academics/`, `tests/`, `urls.py`).
- `settings.py` (`INSTALLED_APPS`) y `urls.py` del proyecto: dos líneas.
- `services/escala.py` y modelo abstracto `RegistroAcademico`.

**Historias relacionadas:** transversal (habilita HU-ACA-05.2 y HU-ACA-05.4).

**Requerimientos asociados:** RF-ACA-16, RNF-ACA-02, RNF-ACA-03.

**Criterios de aceptación:**
- `python manage.py check` pasa con la app registrada.
- `a_escala()` devuelve S/EE/A/I/D/T en los cortes 95, 85, 70, 60 y 40.
- Ninguna plantilla convierte notas a letras.

**Tareas:** grupo 1 (`1.1` a `1.4`).

---

## ISS-ACA-02 — Modelos y migración inicial del módulo académico

**Descripción:** definir las trece entidades del módulo con sus restricciones de integridad y generar la migración inicial.

**Objetivo:** persistir materias, cursos, matrículas, horarios, asistencia, calificaciones e historial con la matrícula como eje.

**Alcance:**
- `academics/models/` (un modelo por archivo) y `models/__init__.py`.
- `academics/migrations/0001_initial.py`.
- Sin cambios de esquema en otras apps.

**Historias relacionadas:** habilita todas las épicas.

**Requerimientos asociados:** RF-ACA-01, RF-ACA-04, RF-ACA-06, RF-ACA-08, RF-ACA-11, RF-ACA-14, RF-ACA-16, RF-ACA-17, RF-ACA-20, RNF-ACA-03.

**Criterios de aceptación:**
- Las restricciones de unicidad y de rango (`0–100` en notas, peso `0–100`) están en la base de datos.
- `makemigrations --check` no detecta cambios pendientes.
- La migración solo crea tablas nuevas.

**Tareas:** grupo 2 (`2.1` a `2.13`).

---

## ISS-ACA-03 — Control de acceso del módulo académico

**Descripción:** centralizar la decisión de permisos en un servicio y aplicarla en todas las vistas, incluyendo el cierre de escritura por periodo académico.

**Objetivo:** cumplir la regla de que nadie edita ni consulta información académica ajena, validado en el servidor.

**Alcance:**
- `academics/services/permisos.py`.
- Decoradores y comprobaciones en todos los controladores del módulo.
- Interruptor de escritura por `PeriodoAcademico.estado`.

**Historias relacionadas:** transversal a HU-ACA-04.1, HU-ACA-05.2, HU-ACA-05.5, HU-ACA-06.3.

**Requerimientos asociados:** RNF-ACA-01, RNF-ACA-03, RNF-ACA-05.

**Criterios de aceptación:**
- Un profesor recibe 403 en cursos ajenos, incluso con una petición POST directa.
- Un estudiante recibe 403 al pedir registros de terceros.
- `bibliotecario`, `conserje` y `enfermero` no entran a la gestión académica.
- Un periodo cerrado rechaza toda escritura.

**Tareas:** grupo 3 (`3.1` a `3.4`) y grupo 11 (`11.2`, `11.3`, `11.9`).

---

## ISS-ACA-04 — Materias y plan de estudios de siete años

**Descripción:** administrar el catálogo de materias obligatorias y optativas y publicar la vista del plan de siete años.

**Objetivo:** cubrir la oferta académica de Hogwarts como dato del sistema, sin perder historial al retirar una materia.

**Alcance:**
- CRUD de materias para Director y Subdirector.
- Vista del plan de siete años.
- Datos iniciales con las siete obligatorias y las cinco optativas de `Context/entorno.md` §6 y §7.

**Historias relacionadas:** HU-ACA-01.1, HU-ACA-01.2, HU-ACA-01.3.

**Requerimientos asociados:** RF-ACA-01, RF-ACA-02, RF-ACA-03, RNF-ACA-05.

**Criterios de aceptación:**
- Una materia con cursos históricos no se puede borrar, solo desactivar.
- Una optativa con año de inicio menor a 3 se rechaza.
- Un profesor recibe 403 al intentar crear una materia.

**Tareas:** grupo 4 (`4.1` a `4.4`).

---

## ISS-ACA-05 — Cursos, asignación de docentes y matrícula

**Descripción:** abrir los cursos del periodo, asignarles docente responsable y matricular estudiantes: automático en obligatorias y por elección en optativas.

**Objetivo:** que cada materia del año tenga profesor y lista de clase.

**Alcance:**
- Formularios de curso y de asignación de docente.
- `services/matricula.py` (matrícula automática idempotente, optativas, retiro).
- Vista "Mis cursos" del profesor.

**Historias relacionadas:** HU-ACA-02.1, HU-ACA-02.2, HU-ACA-02.3, HU-ACA-02.4.

**Requerimientos asociados:** RF-ACA-04, RF-ACA-05, RF-ACA-06, RF-ACA-07.

**Criterios de aceptación:**
- No se pueden abrir dos cursos de la misma materia, año y periodo.
- Solo un usuario del grupo `profesor` puede ser docente responsable.
- La matrícula automática ejecutada dos veces no duplica registros.
- Una optativa se rechaza en Segundo Año, sin cupo o superando el máximo del periodo.
- Un estudiante no puede inscribir a otro.

**Tareas:** grupo 5 (`5.1` a `5.6`) y grupo 11 (`11.4`). Depende de DEP-ACA-01 y DEP-ACA-02 (grupo 12).

---

## ISS-ACA-06 — Horarios de clase y validación de choques

**Descripción:** definir los bloques de clase de cada curso con aula y construir el horario consolidado del estudiante y del profesor.

**Objetivo:** un horario sin choques de aula, docente ni año académico, consultable por quien corresponde.

**Alcance:**
- `services/horario.py::validar_bloque` con consulta de solapamiento.
- Formulario de bloques y vistas "Mi horario" y horario del profesor.
- Hook de notificación de cambios de horario.

**Historias relacionadas:** HU-ACA-03.1, HU-ACA-03.2, HU-ACA-03.3.

**Requerimientos asociados:** RF-ACA-08, RF-ACA-09, RF-ACA-10, RF-ACA-24, RNF-ACA-08.

**Criterios de aceptación:**
- Se rechaza el solapamiento parcial, no solo la coincidencia exacta de hora.
- El error indica el conflicto concreto (aula, docente o año).
- El estudiante ve solo sus cursos matriculados y el profesor solo los suyos.
- El horario no produce desplazamiento horizontal en móvil.

**Tareas:** grupo 6 (`6.1` a `6.5`) y grupo 11 (`11.5`).

---

## ISS-ACA-07 — Registro de asistencia

**Descripción:** registrar la asistencia de cada sesión de clase, calcular el porcentaje acumulado y auditar las correcciones fuera de plazo.

**Objetivo:** seguimiento confiable de la participación, con la lista de clase guardada en una sola operación.

**Alcance:**
- Sesiones de clase y formset de lista de clase con `bulk_create`/`bulk_update`.
- `services/asistencia.py::porcentaje`.
- Corrección con `AnotacionCorreccion` y vista de asistencia del estudiante.

**Historias relacionadas:** HU-ACA-04.1, HU-ACA-04.2, HU-ACA-04.3.

**Requerimientos asociados:** RF-ACA-11, RF-ACA-12, RF-ACA-13, RF-ACA-19, RNF-ACA-03, RNF-ACA-09.

**Criterios de aceptación:**
- Los estados son presente, ausente, tarde y excusado; otro valor se rechaza.
- Guardar dos veces la misma sesión actualiza, no duplica.
- El porcentaje cuenta presente y excusado como asistencia.
- Fuera de plazo, la corrección exige motivo y guarda el valor anterior, el autor y la fecha.

**Tareas:** grupo 7 (`7.1` a `7.5`) y grupo 11 (`11.6`, `11.11`).

---

## ISS-ACA-08 — Calificaciones, nota final y boletín

**Descripción:** crear actividades evaluativas, calificar en escala numérica y mágica, publicar notas y cerrar la nota final de forma inmutable.

**Objetivo:** que el profesor evalúe sus cursos y el estudiante consulte su boletín con la escala del colegio.

**Alcance:**
- CRUD de actividades con control del 100 % de peso.
- Formset de calificación por lotes, publicación y hook de notificación.
- `services/notas.py::nota_final`, cierre y correcciones.
- Boletín del estudiante.

**Historias relacionadas:** HU-ACA-05.1, HU-ACA-05.2, HU-ACA-05.3, HU-ACA-05.4, HU-ACA-05.5.

**Requerimientos asociados:** RF-ACA-14 a RF-ACA-19, RF-ACA-24, RNF-ACA-02, RNF-ACA-03, RNF-ACA-09.

**Criterios de aceptación:**
- Una nota fuera de 0–100 y un peso que excede el 100 % se rechazan.
- El estudiante no ve notas sin publicar.
- La nota final es el promedio ponderado y A o superior es aprobado.
- Una nota final cerrada no se edita: se corrige con anotación de autor, fecha y motivo.

**Tareas:** grupo 8 (`8.1` a `8.7`) y grupo 11 (`11.1`, `11.7`, `11.8`).

---

## ISS-ACA-09 — Plan de siete años, promoción y seguimiento

**Descripción:** mantener el historial académico por año, promover a los estudiantes al cerrar el periodo y ofrecer el seguimiento del rendimiento.

**Objetivo:** representar la trayectoria completa del estudiante y dar visibilidad a quien debe actuar.

**Alcance:**
- `services/historial.py` (recálculo, consulta y contrato de solo lectura para el módulo 4).
- Vistas de historial, promoción, seguimiento por casa y consulta global.

**Historias relacionadas:** HU-ACA-06.1, HU-ACA-06.2, HU-ACA-06.3, HU-ACA-06.4.

**Requerimientos asociados:** RF-ACA-20, RF-ACA-21, RF-ACA-22, RF-ACA-23, RNF-ACA-04, RNF-ACA-05.

**Criterios de aceptación:**
- Los años cerrados son de solo lectura.
- La promoción advierte las obligatorias no aprobadas y no pasa de Séptimo Año.
- El Jefe de Casa solo ve su casa y no puede editar nada.
- Existe un único punto de consulta de notas finales para el módulo 4.

**Tareas:** grupo 9 (`9.1` a `9.6`) y grupo 11 (`11.10`). Depende de DEP-ACA-01 y DEP-ACA-03 (grupo 12).

---

## ISS-ACA-10 — Interfaz, menú e integraciones

**Descripción:** construir las plantillas del módulo sobre el layout existente, conectar los enlaces del menú y dejar el hook de notificaciones.

**Objetivo:** que el módulo se vea y se navegue como el resto del sistema, en español y usable en móvil.

**Alcance:**
- `templates/academics/` extendiendo `base.html` (AdminLTE 4).
- Enlaces de `ROLE_DATA`: "Materias", "Mis materias", "Mi horario", "Calificaciones".
- `services/notificaciones.py::notificar` sin envío real.

**Historias relacionadas:** transversal a HU-ACA-03.2, HU-ACA-05.3, HU-ACA-05.5.

**Requerimientos asociados:** RF-ACA-24, RNF-ACA-07, RNF-ACA-08.

**Criterios de aceptación:**
- Los enlaces del menú llevan a páginas reales según el rol.
- Los formularios tienen etiquetas accesibles y los textos están en español.
- Horario, lista de clase y boletín se ven bien en móvil.

**Tareas:** grupo 10 (`10.1` a `10.4`).

---

## ISS-ACA-11 — Dependencias abiertas con Estudiantes y profesores

**Descripción:** completar las piezas que necesitan el año académico del estudiante, el perfil docente y la casa del jefe de casa.

**Objetivo:** cerrar DEP-ACA-01, DEP-ACA-02 y DEP-ACA-03 cuando el módulo 2 esté integrado en `devops`.

**Alcance:**
- `services/permisos.py` y `services/matricula.py` (único punto de contacto con el módulo 2).
- Vistas que quedan sin publicar mientras la dependencia esté abierta.

**Historias relacionadas:** HU-ACA-02.2, HU-ACA-02.3, HU-ACA-02.4, HU-ACA-06.2, HU-ACA-06.3.

**Requerimientos asociados:** RF-ACA-05, RF-ACA-06, RF-ACA-21, RF-ACA-22.

**Criterios de aceptación:**
- La matrícula automática usa el año académico real del estudiante.
- La asignación de docente valida el perfil docente del módulo 2.
- El Jefe de Casa queda limitado a su casa, con 403 en las demás.

**Tareas:** grupo 12 (`12.1` a `12.5`). **Bloqueado** hasta la integración del módulo 2.

---

## ISS-ACA-12 — Datos de ejemplo, validación y cierre del módulo

**Descripción:** dejar datos de desarrollo, validar las especificaciones y preparar el PR a `devops`.

**Objetivo:** cumplir el contrato mínimo de módulo de `Context/modulos.md` sin tocar otros módulos.

**Alcance:**
- Comando `seed_academico`.
- README del módulo y evidencia de ejecución local.
- `openspec validate agregar-modulo-academico --strict`.

**Historias relacionadas:** cobertura transversal de verificación.

**Requerimientos asociados:** RNF-ACA-04, RNF-ACA-06, RNF-ACA-07.

**Criterios de aceptación:**
- `seed_academico` crea un periodo con materias, cursos, horario, asistencia y notas de muestra.
- Las pruebas del módulo pasan.
- `openspec validate agregar-modulo-academico --strict` termina sin errores.
- El PR `feature/academico` → `devops` incluye migraciones, pruebas y documentación.

**Tareas:** grupo 13 (`13.1` a `13.3`).
