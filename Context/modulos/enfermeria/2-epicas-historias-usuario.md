# Módulo 8 — Enfermería y atención médica — Épicas e historias de usuario

> Épicas, historias de usuario (HU) y criterios de aceptación del módulo. Autor: Santiago Cardona.
> Los requerimientos (RF/RNF) que cita cada épica están en [1-requerimientos.md](1-requerimientos.md). Las especificaciones están en `openspec/changes/agregar-modulo-enfermeria/`.


## EP-ENF-01 — Historia médica

Objetivo: tener en un solo lugar los datos de salud de cada estudiante. (RF-ENF-01 a 03, RF-ENF-17)

- **HU-ENF-01.1** Como Enfermero quiero buscar a un estudiante por nombre o casa para abrir su historia médica.
- **HU-ENF-01.2** Como Enfermero quiero registrar alergias y condiciones crónicas para tenerlas en cuenta en cada atención.
- **HU-ENF-01.3** Como estudiante quiero ver mi historia médica para saber qué tiene registrado la enfermería.

Criterios de aceptación:
- Todo estudiante con `StudentProfile` tiene una historia, creada vacía la primera vez que se abre.
- Las alergias se muestran resaltadas al registrar una atención.
- Un estudiante que intenta abrir la historia de otro recibe un error 403.
- Cada vez que alguien abre una historia queda un registro de auditoría.

## EP-ENF-02 — Citas médicas

Objetivo: que los estudiantes pidan atención sin ir en persona y que el Enfermero organice su agenda. (RF-ENF-04 a 06)

- **HU-ENF-02.1** Como estudiante quiero pedir una cita indicando el motivo para ser atendido.
- **HU-ENF-02.2** Como estudiante quiero cancelar una cita que ya no necesito.
- **HU-ENF-02.3** Como Enfermero quiero ver la agenda del día y de la semana para organizar las atenciones.
- **HU-ENF-02.4** Como Enfermero quiero confirmar o reprogramar una cita.

Criterios de aceptación:
- Una cita nueva queda en estado "solicitada".
- Solo se puede pasar a "atendida" una cita confirmada, y al hacerlo se abre el registro de atención.
- El estudiante solo puede cancelar sus citas que aún no han sido atendidas.
- No se aceptan citas en fechas pasadas.

## EP-ENF-03 — Atención, tratamientos y hospitalización

Objetivo: dejar registro de cada atención, incluidas lesiones, maldiciones y hospitalizaciones. (RF-ENF-07 a 10)

- **HU-ENF-03.1** Como Enfermero quiero registrar una atención con tipo, diagnóstico y tratamiento.
- **HU-ENF-03.2** Como Enfermero quiero registrar una urgencia sin cita previa.
- **HU-ENF-03.3** Como Enfermero quiero hospitalizar a un estudiante y darle de alta.
- **HU-ENF-03.4** Como jefe de casa quiero saber si un estudiante de mi casa está hospitalizado, sin ver el motivo.

Criterios de aceptación:
- Los tipos de atención disponibles son: lesión, maldición, enfermedad, accidente de Quidditch y otro.
- Un estudiante no puede tener dos hospitalizaciones abiertas a la vez.
- El alta exige fecha y nota de salida.
- Las atenciones no se pueden borrar (RNF-ENF-03).

## EP-ENF-04 — Medicamentos y pociones

Objetivo: controlar el inventario y saber qué se entregó a quién. (RF-ENF-11 a 13)

- **HU-ENF-04.1** Como Enfermero quiero administrar el catálogo de medicamentos y pociones.
- **HU-ENF-04.2** Como Enfermero quiero registrar qué medicamento entregué en una atención y en qué cantidad.
- **HU-ENF-04.3** Como Enfermero quiero recibir un aviso cuando un medicamento esté por agotarse.

Criterios de aceptación:
- El stock nunca queda negativo: no se puede entregar más de lo disponible.
- Cada entrega queda ligada a una atención.
- El aviso de stock bajo aparece en el dashboard del Enfermero.

## EP-ENF-05 — Incapacidades

Objetivo: justificar ausencias sin exponer información médica. (RF-ENF-14, RF-ENF-15)

- **HU-ENF-05.1** Como Enfermero quiero emitir una incapacidad con fechas y recomendaciones.
- **HU-ENF-05.2** Como profesor quiero ver qué estudiantes tienen incapacidad vigente para justificar su ausencia.
- **HU-ENF-05.3** Como estudiante quiero ver mis incapacidades.

Criterios de aceptación:
- La fecha de fin no puede ser anterior a la de inicio.
- Profesores y jefes de casa ven estudiante, fechas y recomendaciones, nunca el diagnóstico.
- Una incapacidad vencida deja de aparecer como vigente.

## EP-ENF-06 — Reportes y auditoría

Objetivo: dar a la dirección una visión global y garantizar el control de acceso. (RF-ENF-16 a 18)

- **HU-ENF-06.1** Como Enfermero quiero ver en mi dashboard las citas del día, los hospitalizados y las alertas de stock.
- **HU-ENF-06.2** Como Director quiero ver cuántas atenciones hubo por tipo, por casa y por periodo.
- **HU-ENF-06.3** Como Director quiero ver quién consultó la historia de un estudiante.

Criterios de aceptación:
- Los reportes del Subdirector solo muestran totales, sin nombres ni diagnósticos.
- Los reportes se pueden filtrar por fechas y por casa.
- El registro de auditoría no se puede editar desde la aplicación.

