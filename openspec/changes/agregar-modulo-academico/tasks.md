## 1. Estructura de la app

- [ ] 1.1 Crear la app `academics` con carpetas `models/`, `controllers/`, `services/`, `templates/academics/`, `tests/` y `urls.py`
- [ ] 1.2 Registrar `academics` en `INSTALLED_APPS` e incluir sus URLs bajo `/academico/` en `urls.py`
- [ ] 1.3 Crear el modelo abstracto `RegistroAcademico` (creado_por, creado_en, actualizado_en)
- [ ] 1.4 Implementar `services/escala.py` con `a_escala(nota)` (S 95–100, EE 85–94, A 70–84, I 60–69, D 40–59, T 0–39) y `aprueba(nota)`

## 2. Modelos y migraciones

- [ ] 2.1 Crear `Materia` (nombre único, tipo con `TextChoices`, descripcion, anio_desde, anio_hasta, activa) con validación de optativas desde Tercer Año
- [ ] 2.2 Crear `PeriodoAcademico` (nombre, fecha_inicio, fecha_fin, estado con `TextChoices`)
- [ ] 2.3 Crear `Curso` (anio_academico 1–7, cupo, activo) con FK a `Materia`, `PeriodoAcademico` y docente, y `UniqueConstraint(materia, anio_academico, periodo)`
- [ ] 2.4 Crear `Matricula` (estado, fecha_matricula) con FK a `Curso` y `StudentProfile` y `UniqueConstraint(curso, student_profile)`
- [ ] 2.5 Crear `BloqueHorario` (dia_semana, hora_inicio, hora_fin) y `SesionHorario` (aula) con FK a `Curso`
- [ ] 2.6 Crear `SesionClase` (fecha, tema, cancelada) con FK a `Curso`
- [ ] 2.7 Crear `RegistroAsistencia` (estado con `TextChoices`, observacion) con FK a `SesionClase` y `Matricula` y `UniqueConstraint(sesion_clase, matricula)`
- [ ] 2.8 Crear `ActividadEvaluativa` (nombre, tipo teorica/practica, fecha, peso) con `CheckConstraint(0 < peso <= 100)`
- [ ] 2.9 Crear `Calificacion` (nota_numerica, nota_escala derivada, publicada) con `CheckConstraint(0 <= nota_numerica <= 100)` y `UniqueConstraint(actividad, matricula)`
- [ ] 2.10 Crear `NotaFinalCurso` (promedio_numerico, nota_escala, aprobado, cerrada, fecha_cierre) con `OneToOneField` a `Matricula`
- [ ] 2.11 Crear `AnotacionCorreccion` (motivo, valor_anterior, valor_nuevo, autor) para notas finales y asistencia
- [ ] 2.12 Crear `HistorialAcademico` (anio_academico, promedio_anual, estado) con FK a `StudentProfile` y `PeriodoAcademico`
- [ ] 2.13 Exportar los modelos en `models/__init__.py` y generar la migración inicial

## 3. Permisos y control de acceso

- [ ] 3.1 Implementar `services/permisos.py` con `es_docente_de(usuario, curso)`, `puede_gestionar_oferta(usuario)`, `puede_ver_matricula(usuario, matricula)` y `filtrar_cursos_visibles(usuario, qs)`
- [ ] 3.2 Proteger todas las vistas con `@login_required` y lanzar `PermissionDenied` (403) según el servicio
- [ ] 3.3 Bloquear a `bibliotecario`, `conserje` y `enfermero` en las páginas de gestión académica
- [ ] 3.4 Implementar el interruptor de escritura por `PeriodoAcademico.estado` en los servicios de matrícula, asistencia y calificación

## 4. Materias y plan de estudios

- [ ] 4.1 CRUD de materias para Director y Subdirector, con desactivación en lugar de borrado cuando hay historial
- [ ] 4.2 Validación de nombre único y de año mínimo de las optativas (Tercer Año)
- [ ] 4.3 Vista del plan de siete años, consultable por cualquier usuario autenticado del módulo
- [ ] 4.4 Comando o migración de datos con las siete materias obligatorias y las cinco optativas de `Context/entorno.md`

## 5. Cursos, docentes y matrícula

- [ ] 5.1 Formulario de apertura de curso (materia activa, año 1–7, periodo abierto) con validación de curso duplicado
- [ ] 5.2 Asignación y reasignación del docente responsable, limitada a usuarios del grupo `profesor`, con registro del cambio
- [ ] 5.3 Vista "Mis cursos" del profesor con su lista de clase
- [ ] 5.4 Servicio `services/matricula.py::matricular_obligatorias(anio, periodo)` idempotente, con listado de estudiantes pendientes
- [ ] 5.5 Inscripción de optativas por el propio estudiante, con validación de año, periodo de inscripción, máximo de optativas y cupo
- [ ] 5.6 Retiro de matrícula conservando calificaciones y asistencia

## 6. Horarios

- [ ] 6.1 Implementar `services/horario.py::validar_bloque` con la consulta de solapamiento (aula, docente y año académico)
- [ ] 6.2 Formulario de bloques de clase del curso (día, hora inicio, hora fin, aula) con el conflicto concreto en el error
- [ ] 6.3 Vista "Mi horario" del estudiante, construida solo con sus matrículas activas
- [ ] 6.4 Vista del horario del profesor, con enlace a la lista de clase de cada curso
- [ ] 6.5 Invocar el hook de notificaciones al crear, modificar o eliminar un bloque de un curso con estudiantes

## 7. Asistencia

- [ ] 7.1 Creación de sesiones de clase del curso (fecha, tema, cancelada)
- [ ] 7.2 Formset de lista de clase con los cuatro estados, guardado con `bulk_create`/`bulk_update` en una transacción
- [ ] 7.3 Función `services/asistencia.py::porcentaje(matricula)` contando presente y excusado como asistencia, y "no disponible" sin sesiones
- [ ] 7.4 Corrección dentro del plazo sin motivo y fuera del plazo con motivo, creando `AnotacionCorreccion`
- [ ] 7.5 Vista de asistencia del estudiante, limitada a sus propios registros

## 8. Calificaciones

- [ ] 8.1 CRUD de actividades evaluativas por el docente responsable, con validación de que los pesos no excedan el 100 %
- [ ] 8.2 Formset de calificación de la lista de clase (0–100) con conversión a escala mágica y guardado por lotes
- [ ] 8.3 Publicación de calificaciones por actividad e invocación del hook de notificaciones
- [ ] 8.4 Función `services/notas.py::nota_final(matricula)` con el promedio ponderado y el estado de aprobación
- [ ] 8.5 Cierre de la nota final con advertencias de peso incompleto y de estudiantes sin calificar
- [ ] 8.6 Nota final inmutable tras el cierre, con corrección mediante `AnotacionCorreccion`
- [ ] 8.7 Boletín del estudiante con nota numérica, escala mágica y solo lo publicado

## 9. Plan de siete años y seguimiento

- [ ] 9.1 Función `services/historial.py::recalcular(student_profile, periodo)` con promedio anual y estado del año
- [ ] 9.2 Vista de historial académico del estudiante, con los años cerrados en solo lectura
- [ ] 9.3 Promoción de año por Director y Subdirector, con advertencia de obligatorias no aprobadas y tope en Séptimo Año
- [ ] 9.4 Vista de seguimiento por casa para el Jefe de Casa (promedio, asistencia y materias en riesgo), sin edición
- [ ] 9.5 Consulta global de historial y asistencia para Director y Subdirector
- [ ] 9.6 Función de solo lectura `services/historial.py::notas_finales(student_profile, materia=None)` como contrato para el módulo 4

## 10. Interfaz e integración

- [ ] 10.1 Plantillas que extienden `base.html` (AdminLTE 4), en español, con etiquetas accesibles y responsive (layout académico para profesor y jefe de casa; estudiantil para estudiante)
- [ ] 10.2 Apuntar los enlaces del menú en `ROLE_DATA` ("Materias", "Mis materias", "Mi horario", "Calificaciones") a las rutas del módulo
- [ ] 10.3 Crear el hook `services/notificaciones.py::notificar` (sin envío real) para el módulo 10
- [ ] 10.4 Verificar que las vistas de horario, lista de clase y boletín no produzcan desplazamiento horizontal en móvil

## 11. Pruebas

- [ ] 11.1 Pruebas de la escala: los cortes 95/85/70/60/40 devuelven S/EE/A/I/D/T y el aprobado empieza en A
- [ ] 11.2 Pruebas de permisos: profesor solo en sus cursos (403 en ajenos); estudiante solo en sus registros (403 en los de terceros); `bibliotecario`, `conserje` y `enfermero` sin acceso
- [ ] 11.3 Pruebas de acceso anónimo: redirect a login en todas las páginas del módulo
- [ ] 11.4 Pruebas de matrícula: automática idempotente; optativa rechazada en Segundo Año, sin cupo o fuera del máximo; inscripción de un tercero rechazada con 403
- [ ] 11.5 Pruebas de horario: choque de aula, de docente y de año académico rechazados, incluido el solapamiento parcial
- [ ] 11.6 Pruebas de asistencia: estados válidos, registro único por sesión, porcentaje con excusado y corrección fuera de plazo con anotación
- [ ] 11.7 Pruebas de calificaciones: nota fuera de 0–100 rechazada, pesos que exceden el 100 % rechazados, promedio ponderado correcto y nota no publicada invisible para el estudiante
- [ ] 11.8 Pruebas de inmutabilidad: nota final cerrada no editable; corrección registrada con autor, fecha y motivo
- [ ] 11.9 Pruebas de periodo cerrado: ninguna escritura de notas, asistencia ni matrícula
- [ ] 11.10 Pruebas de promoción: advertencia con obligatorias no aprobadas y rechazo más allá de Séptimo Año
- [ ] 11.11 Prueba de consultas: la lista de clase con 40 estudiantes se guarda por lotes y se lee sin N+1

## 12. Abiertas — dependen de Estudiantes y profesores (módulo 2)

> Se cierran cuando el módulo 2 (`feature/estudiantes-profesores`) esté integrado en `devops` con los contratos indicados en `design.md` → Dependencias abiertas.

- [ ] 12.1 [DEP-ACA-01] Implementar `anio_de_estudiante(student_profile)` con el contrato del módulo 2 y conectar la matrícula automática de obligatorias
- [ ] 12.2 [DEP-ACA-01] Validar el año del estudiante en la inscripción de optativas (Tercer Año o superior) y escribir el año en la promoción
- [ ] 12.3 [DEP-ACA-02] Implementar `es_docente(usuario)` y validar en la asignación de curso que el profesor puede impartir esa materia
- [ ] 12.4 [DEP-ACA-03] Implementar `casa_de_jefe(usuario)` y limitar el seguimiento del Jefe de Casa a los estudiantes de su casa
- [ ] 12.5 [DEP-ACA-01/02/03] Pruebas de los tres contratos: matrícula por año, docente habilitado por materia y Jefe de Casa restringido a su casa con 403 en las demás

## 13. Datos de ejemplo, validación y cierre

- [ ] 13.1 Comando `seed_academico` con datos ficticios (periodo vigente, doce materias, cursos de Primer a Tercer Año con docente, horario, sesiones, actividades y notas de muestra)
- [ ] 13.2 README del módulo con rutas, roles, escala de calificaciones y los hooks de integración
- [ ] 13.3 Ejecutar `openspec validate agregar-modulo-academico --strict` y abrir el PR a `devops`
