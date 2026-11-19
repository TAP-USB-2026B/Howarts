# Módulo 3 — Gestión académica

> Requerimientos del módulo académico de SIG-Hogwarts.
> Cubre el corazón educativo del colegio: las asignaturas del mundo mágico, los cursos de cada año, los horarios de clase, la asistencia, las calificaciones en la escala S–T y el seguimiento del plan de siete años.

## 1. Ficha del módulo

| Campo | Valor |
|---|---|
| Rama | `feature/academico` (creada desde `devops`) |
| PR destino | `devops` |
| Responsable principal (P) | Fernanda32k |
| Colaborador (C) | violetav248 |
| Dependencias | Módulo 2 *Estudiantes y profesores* (`StudentProfile`, perfil docente, año académico) y permisos existentes (grupos de Django, `ROLE_DATA`) |
| Orden de integración | 3 (después de Estudiantes y profesores y del Portal público) |
| Fase del MVP | Fase 1 (`Context/especificacion.md` §21) |
| App Django sugerida | `academics` (`Context/especificacion.md` §20) |

Fuentes: `Context/modulos.md` §3; `Context/especificacion.md` §7 (layouts), §8 (gestión de estudiantes y profesores), §9 (materias obligatorias y optativas) y §10 (escala de calificaciones); `Context/entorno.md` §5 (duración de siete años, septiembre a junio), §6, §7 y §15 (entidades y relaciones del dominio); `Context/spec.md` y `Context/UX-es.md` (versión en inglés del mismo diseño); y el código actual (`views.py` → `ROLE_DATA`, `models/student.py` → `StudentProfile`).

## 2. Alcance

### Incluye

- Catálogo de materias obligatorias (Transformaciones, Encantamientos, Pociones, Herbología, Historia de la Magia, Astronomía, Defensa Contra las Artes Oscuras) y optativas (Aritmancia, Runas Antiguas, Estudios Muggles, Adivinación, Cuidado de Criaturas Mágicas).
- Cursos por año académico y periodo: un curso es una materia impartida en un año del plan de estudios, con docente asignado y estudiantes matriculados.
- Asignación de docentes a cursos.
- Horario semanal por curso (día, bloque, aula) y horario consolidado del estudiante y del profesor.
- Registro de asistencia por sesión de clase, con estados y justificaciones.
- Calificaciones por actividad evaluativa y nota final del curso en la escala mágica S, EE, A, I, D, T.
- Plan de siete años: inscripción del estudiante en su año, promoción al año siguiente, historial académico acumulado y seguimiento del rendimiento.

### No incluye

- Autenticación o un nuevo sistema de roles: se reutiliza el login y los grupos actuales.
- Exámenes TIMO y ÉXTASIS: son del módulo 4 (`feature/examenes-timo-extasis`). Aquí solo se expone el historial de notas que ese módulo consume y se deja el punto de integración del prerrequisito de nota mínima para materias avanzadas de Sexto y Séptimo Año.
- Puntos de la Copa de las Casas ni reportes disciplinarios (módulos 5 y 9): una calificación baja no descuenta puntos de casa.
- Dashboard y gráficas agregadas (módulo 12): este módulo entrega los datos, no las visualizaciones analíticas.
- Notificaciones por lechuza (módulo 10): solo se deja el punto de integración.
- CRUD de estudiantes y profesores (módulo 2): aquí se consumen, no se crean.

## 3. Roles y permisos

Se usan los grupos ya definidos en `ROLE_DATA`. No se crean grupos nuevos de Django.

| Rol (grupo) | Puede hacer |
|---|---|
| `director` | Todo: crear y editar materias, cursos y horarios, asignar docentes, consultar asistencia, calificaciones e historiales de cualquier estudiante, promover años académicos. |
| `subdirector` | Administración académica: mismas acciones de gestión que el Director (materias, cursos, horarios, asignación docente, consulta global). No borra registros históricos. |
| `profesor` | Gestionar **solo sus cursos**: ver su lista de estudiantes, registrar asistencia, crear actividades evaluativas, calificar y cerrar la nota final. Consultar su propio horario. |
| `jefe_casa` | Consultar el rendimiento académico y la asistencia de los estudiantes **de su casa**. No califica cursos que no imparte (si además es profesor, lo hace con su rol de profesor). |
| `estudiante` | Consultar **solo lo propio**: sus materias, su horario, sus calificaciones, su asistencia y su historial académico. Elegir materias optativas desde Tercer Año dentro del periodo de inscripción. |
| `prefecto` | Lo mismo que un estudiante sobre sus propios datos. No ve calificaciones de terceros. |
| Premio Anual (Head Boy/Girl) | No es un grupo de Django hoy; usa el layout estudiantil (`Context/spec.md` §7) y tiene el mismo acceso que un estudiante sobre sus propios datos. |
| Resto (`bibliotecario`, `conserje`, `enfermero`) | Sin acceso al módulo académico, salvo la consulta del calendario de clases cuando lo requiera su función operativa. |

Regla general: **nadie edita información académica ajena**. Un profesor solo toca los cursos que tiene asignados; un estudiante solo lee sus propios registros; la consulta global es exclusiva de Director, Subdirector y, limitada a su casa, del Jefe de Casa.

## 4. Requerimientos funcionales

| ID | Requerimiento | Prioridad |
|---|---|---|
| RF-ACA-01 | El sistema mantiene un catálogo de materias con nombre, tipo (obligatoria/optativa), descripción y años del plan en que se imparte. | Alta |
| RF-ACA-02 | El sistema registra las siete materias obligatorias de Primer a Quinto Año y las cinco optativas disponibles desde Tercer Año. | Alta |
| RF-ACA-03 | El Director y el Subdirector pueden crear, editar y desactivar materias; una materia con cursos históricos se desactiva, no se borra. | Media |
| RF-ACA-04 | El sistema gestiona cursos, donde un curso es la combinación de una materia, un año académico (1 a 7) y un periodo escolar (1 de septiembre a junio). | Alta |
| RF-ACA-05 | El Director y el Subdirector pueden asignar un docente responsable a cada curso; un profesor puede tener varios cursos y un curso tiene un único docente responsable. | Alta |
| RF-ACA-06 | El sistema matricula estudiantes en los cursos de su año: las materias obligatorias se matriculan automáticamente y las optativas las elige el estudiante desde Tercer Año. | Alta |
| RF-ACA-07 | El sistema valida que un estudiante no quede matriculado dos veces en el mismo curso ni en más optativas de las permitidas por periodo. | Media |
| RF-ACA-08 | El sistema define el horario semanal de cada curso con día, bloque horario y aula. | Alta |
| RF-ACA-09 | El sistema rechaza un horario que produzca choque de aula, de docente o de año académico en el mismo día y bloque. | Alta |
| RF-ACA-10 | El estudiante puede consultar su horario semanal consolidado y el profesor el suyo. | Alta |
| RF-ACA-11 | El profesor del curso puede registrar la asistencia de cada sesión de clase, marcando por estudiante: presente, ausente, tarde o excusado. | Alta |
| RF-ACA-12 | El sistema calcula el porcentaje de asistencia de cada estudiante por curso y periodo. | Media |
| RF-ACA-13 | El sistema permite corregir el registro de asistencia de una sesión dentro de un plazo definido; después, la corrección exige justificación y queda auditada. | Media |
| RF-ACA-14 | El profesor del curso puede crear actividades evaluativas (teórica o práctica, según `Context/especificacion.md` §10) con nombre, tipo, fecha y peso porcentual. | Alta |
| RF-ACA-15 | El sistema valida que la suma de los pesos de las actividades de un curso no exceda el 100 %. | Media |
| RF-ACA-16 | El profesor registra la calificación de cada estudiante por actividad en escala numérica de 0 a 100, y el sistema la traduce a la escala mágica: S (95–100), EE (85–94), A (70–84), I (60–69), D (40–59), T (0–39). | Alta |
| RF-ACA-17 | El sistema calcula la nota final del curso como el promedio ponderado de las actividades y la expresa en escala mágica; A o superior se considera aprobado. | Alta |
| RF-ACA-18 | El profesor puede cerrar la nota final de su curso; una vez cerrada, no se edita: se corrige mediante una anotación que registra autor, fecha y motivo. | Alta |
| RF-ACA-19 | El estudiante puede consultar sus materias, sus calificaciones por actividad, su nota final y su asistencia; solo ve calificaciones publicadas. | Alta |
| RF-ACA-20 | El sistema mantiene el historial académico del estudiante a lo largo del plan de siete años, con las materias y notas finales de cada año. | Alta |
| RF-ACA-21 | El Director y el Subdirector pueden promover a un estudiante al año siguiente al cerrar el periodo; el sistema advierte cuando el estudiante tiene materias obligatorias no aprobadas. | Media |
| RF-ACA-22 | El Jefe de Casa puede consultar el rendimiento académico y la asistencia de los estudiantes de su casa. | Media |
| RF-ACA-23 | El sistema expone el historial de notas finales para que el módulo 4 valide el prerrequisito de nota mínima TIMO en materias avanzadas de Sexto y Séptimo Año (punto de integración). | Baja |
| RF-ACA-24 | El sistema notifica al estudiante la publicación de calificaciones y los cambios de horario (punto de integración con el módulo 10). | Baja |

## 5. Requerimientos no funcionales

| ID | Requerimiento |
|---|---|
| RNF-ACA-01 | **Aislamiento de datos ajenos**: un profesor solo accede a los cursos que tiene asignados y un estudiante solo a sus propios registros; la validación se hace en el servidor y devuelve 403, no se oculta solo en la plantilla. |
| RNF-ACA-02 | **Escala única**: la conversión de nota numérica a escala mágica (S, EE, A, I, D, T) está en un único punto del código y es la misma en vistas, reportes y exportaciones. |
| RNF-ACA-03 | **Trazabilidad**: toda calificación, cierre de nota y registro de asistencia guarda autor, fecha de creación y fecha de última modificación asignadas automáticamente. |
| RNF-ACA-04 | **Datos reales**: promedios, porcentajes de asistencia e historial se calculan desde los registros persistidos; no hay datos ficticios en producción. |
| RNF-ACA-05 | **Integridad del periodo**: cerrar un periodo académico no borra datos; el historial de años anteriores es de solo lectura. |
| RNF-ACA-06 | **Pruebas**: hay pruebas automáticas de control de acceso por rol, de conversión de escala, de cálculo de promedio ponderado y porcentaje de asistencia, y de detección de choques de horario. |
| RNF-ACA-07 | **Interfaz**: se usa el layout existente (`base.html`, AdminLTE 4) con el layout académico para profesores y jefes de casa y el estudiantil para estudiantes; textos en español; nombres de materias según `Context/entorno.md`; formularios con etiquetas accesibles. |
| RNF-ACA-08 | **Responsive**: las vistas de horario, lista de clase y boletín funcionan en móvil, sin desplazamiento horizontal. |
| RNF-ACA-09 | **Rendimiento del registro masivo**: la lista de clase con asistencia o notas de hasta 40 estudiantes se guarda en una sola operación, sin una consulta por estudiante (sin N+1). |

## 6. Modelo de datos propuesto

Propuesta inicial; se ajusta al implementar. Un modelo por archivo, clase en singular (`models/README.md`).

| Entidad | Campos principales | Relaciones |
|---|---|---|
| `Materia` | nombre, tipo (obligatoria/optativa), descripcion, anio_desde, anio_hasta, activa | — |
| `PeriodoAcademico` | nombre (ej. 2026–2027), fecha_inicio, fecha_fin, estado (abierto/cerrado) | — |
| `Curso` | anio_academico (1–7), cupo, activo | N a 1 con `Materia`; N a 1 con `PeriodoAcademico`; N a 1 con docente (usuario del grupo `profesor`) |
| `Matricula` | estado (activa/retirada), fecha_matricula | N a 1 con `Curso`; N a 1 con `StudentProfile` |
| `BloqueHorario` | dia_semana, hora_inicio, hora_fin | — |
| `SesionHorario` | aula | N a 1 con `Curso`; N a 1 con `BloqueHorario` |
| `SesionClase` | fecha, tema, cancelada | N a 1 con `Curso` |
| `RegistroAsistencia` | estado (presente/ausente/tarde/excusado), observacion | N a 1 con `SesionClase`; N a 1 con `Matricula` |
| `ActividadEvaluativa` | nombre, tipo (teorica/practica), fecha, peso | N a 1 con `Curso` |
| `Calificacion` | nota_numerica (0–100), nota_escala (S/EE/A/I/D/T, derivada), publicada | N a 1 con `ActividadEvaluativa`; N a 1 con `Matricula` |
| `NotaFinalCurso` | promedio_numerico, nota_escala, aprobado, cerrada, fecha_cierre | 1 a 1 con `Matricula` |
| `AnotacionCorreccion` | motivo, valor_anterior, valor_nuevo | N a 1 con `NotaFinalCurso` o `RegistroAsistencia`; autor |
| `HistorialAcademico` | anio_academico, promedio_anual, estado (aprobado/reprobado/en curso) | N a 1 con `StudentProfile`; N a 1 con `PeriodoAcademico` |

Todas las entidades llevan `creado_por`, `creado_en` y `actualizado_en`, heredados de un modelo abstracto `RegistroAcademico`.

## 7. Dependencias e integración

| Módulo | Relación |
|---|---|
| 2. Estudiantes y profesores | **Dependencia principal.** Necesita el año académico y el historial del estudiante (`Context/spec.md` §8 → *Student Management*), el perfil docente con las materias que imparte y su horario de clases (§8 → *Professor Management*) y la casa asignada al Jefe de Casa. Ver DEP-ACA-01 a DEP-ACA-03. |
| 4. Exámenes TIMO y ÉXTASIS | Depende de este módulo. Consume materias, cursos e historial de notas finales; aquí se expone el prerrequisito de nota mínima para materias avanzadas (RF-ACA-23). |
| 9. Conserjería e instalaciones | Punto de integración futuro: las aulas del horario podrían venir del catálogo de instalaciones. Por ahora el aula es un campo de texto. |
| 10. Eventos y comunicaciones | Punto de integración: notificar publicación de calificaciones y cambios de horario (RF-ACA-24). |
| 12. Dashboard y reportes | Consume promedios por materia, distribución de calificaciones y porcentajes de asistencia; nunca edita registros académicos. |

## 8. Dependencias abiertas

| ID | Qué se necesita del módulo 2 | Requisitos afectados | Estado |
|---|---|---|---|
| DEP-ACA-01 | Año académico del estudiante (1 a 7) en el perfil, para matricular en los cursos de su año y para habilitar optativas desde Tercer Año. | RF-ACA-06, RF-ACA-21 | Abierta |
| DEP-ACA-02 | Perfil docente: dado un usuario del grupo `profesor`, saber que es docente y qué materias puede impartir, para asignarlo a un curso. | RF-ACA-05 | Abierta |
| DEP-ACA-03 | Casa asignada a cada jefe de casa, para limitar su consulta a los estudiantes de su casa. | RF-ACA-22 | Abierta |

Mientras estén abiertas, el módulo trabaja contra un contrato aislado (ver `design.md` → Dependencias abiertas) y las tareas correspondientes quedan en el grupo 12 de `tasks.md`.

## 9. Preguntas abiertas

1. ¿Cuántas optativas puede tomar un estudiante por periodo desde Tercer Año?
2. ¿El periodo académico se divide en trimestres o se califica un único periodo anual de septiembre a junio?
3. ¿Qué nota mínima de la escala se exige para aprobar una materia: A (70) como indica la escala, o I (60) con recuperación?
4. ¿Un estudiante con una obligatoria reprobada repite el año completo o solo la materia?
5. ¿El aula es texto libre o debe venir del catálogo de instalaciones del módulo 9?
6. ¿Astronomía y Herbología tienen bloques especiales (nocturno, invernadero) que el horario deba tratar distinto?
