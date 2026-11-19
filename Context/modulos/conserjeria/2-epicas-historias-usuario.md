# Módulo 9 — Épicas e historias de usuario

> Historias derivadas de los RF de [1-requerimientos.md](1-requerimientos.md). Cada historia conserva identificadores y criterios observables; las dependencias abiertas no se dan por resueltas.

## EP-CON-01 — Instalaciones y disponibilidad

Objetivo: que la comunidad conozca y respete el estado de los espacios, y que los módulos consumidores consulten disponibilidad.

### HU-CON-01.1 — Registrar instalación (RF-INS-01)
**Como** Director o Subdirector, **quiero** registrar nombre, tipo, ubicación y capacidad **para** mantener el catálogo del castillo.

Criterios de aceptación:
- Un registro válido contiene los cuatro datos y queda disponible en el catálogo.
- Nombre vacío, capacidad no válida o nombre duplicado se rechazan con explicación.
- Los demás roles no pueden crear instalaciones.

### HU-CON-01.2 — Editar o desactivar sin borrar historial (RF-INS-02)
**Como** Director o Subdirector, **quiero** editar o desactivar una instalación **para** mantener el catálogo sin perder trazabilidad.

Criterios de aceptación:
- Solo Dirección puede editar o desactivar.
- Desactivar no elimina tareas, incidencias ni vínculos históricos.
- Una instalación inactiva no aparece como disponible a Eventos.

### HU-CON-01.3 — Buscar instalaciones (RF-INS-03)
**Como** usuario autenticado, **quiero** buscar por nombre, tipo, ubicación o estado **para** localizar un espacio.

Criterios de aceptación:
- El catálogo permite consultar y filtrar por cada campo.
- Un rol sin privilegios de edición solo recibe información de lectura.
- Una búsqueda sin coincidencias muestra un estado vacío comprensible.

### HU-CON-01.4 — Cambiar estado con motivo (RF-INS-04)
**Como** Conserje, Director o Subdirector, **quiero** cambiar disponibilidad dejando el motivo **para** comunicar restricciones operativas.

Criterios de aceptación:
- Solo los roles de la historia pueden cambiar estado.
- Estados admitidos: disponible, en mantenimiento y cerrada.
- No se guarda el cambio sin motivo.

### HU-CON-01.5 — Cierre temporal (RF-INS-05)
**Como** Director o Subdirector, **quiero** cerrar temporalmente un espacio y registrar una fecha estimada de reapertura **para** comunicar cuándo se prevé habilitarlo.

Criterios de aceptación:
- El espacio cerrado se informa como no disponible.
- La fecha estimada se puede consultar y no se interpreta como reserva confirmada.
- Solo Dirección puede ejecutar la acción.

### HU-CON-01.6 — Historial de mantenimiento (RF-INS-06)
**Como** Conserje o Dirección, **quiero** consultar las tareas de mantenimiento cerradas de una instalación **para** conocer intervenciones anteriores.

Criterios de aceptación:
- El historial identifica tarea, responsable, fecha y observaciones.
- Completar tareas nuevas no elimina las anteriores.
- Usuarios sin rol gestor no reciben detalle operativo restringido si la política de permisos así lo determina.

### HU-CON-01.7 — Consultar disponibilidad desde otros módulos (RF-INS-07)
**Como** módulo consumidor, **quiero** consultar si una instalación está disponible en un momento dado **para** evitar programar actividades en espacios cerrados.

Criterios de aceptación:
- La consulta distingue instalación inexistente/inactiva, cerrada, en mantenimiento y disponible.
- El contrato acepta un momento de consulta y documenta zona horaria.
- Eventos lo consume cuando su contrato esté integrado (DEP-CON-03).

## EP-CON-02 — Incidencias y mantenimiento

Objetivo: registrar novedades del castillo, priorizar su atención y conservar el historial de trabajo.

### HU-CON-02.1 — Reportar una incidencia (RF-INC-01)
**Como** usuario autenticado, **quiero** seleccionar instalación, describir el problema y señalar urgencia **para** informar al equipo.

Criterios de aceptación:
- La instalación, descripción y urgencia percibida son obligatorias.
- El usuario autenticado y la fecha quedan asociados automáticamente.
- La incidencia inicia abierta y con prioridad asignada.

### HU-CON-02.2 — Ajustar prioridad (RF-INC-02)
**Como** Conserje, **quiero** ajustar la prioridad percibida **para** ordenar la atención según impacto.

Criterios de aceptación:
- Valores permitidos: baja, media, alta y urgente.
- La prioridad percibida originalmente se conserva separada de la priorización operativa.
- Solo Conserje puede modificarla. Dirección conserva consulta global y estadísticas según la matriz.

### HU-CON-02.3 — Asignar tarea (RF-INC-03)
**Como** Conserje, **quiero** crear y asignar una tarea de limpieza o mantenimiento vinculada a una incidencia **para** coordinar su resolución.

Criterios de aceptación:
- Tarea tiene instalación y responsable.
- Si deriva de incidencia, ambas pertenecen a la misma instalación.
- La tarea puede registrar fecha programada y observaciones.

### HU-CON-02.4 — Actualizar tarea (RF-INC-04)
**Como** Conserje, **quiero** actualizar estado y observaciones de una tarea **para** dejar constancia de su avance.

Criterios de aceptación:
- Estados: pendiente, en curso y completada.
- Para completarla se requiere responsable y observación.
- Se conserva fecha de finalización y el historial previo.

### HU-CON-02.5 — Cerrar incidencia (RF-INC-05)
**Como** Conserje, **quiero** cerrar una incidencia con observación final **para** dejar constancia de la solución.

Criterios de aceptación:
- La observación final no puede estar vacía.
- Una incidencia cerrada es terminal y no tiene acción de reapertura.
- Si el problema vuelve se registra una incidencia nueva.

### HU-CON-02.6 — Mantenimiento preventivo (RF-INC-06)
**Como** Conserje, **quiero** programar tareas preventivas sin incidencia **para** mantener espacios antes de una falla.

Criterios de aceptación:
- La tarea preventiva requiere instalación, responsable y descripción.
- No se exige incidencia vinculada.
- Si la tarea afecta disponibilidad, el espacio se marca no disponible durante la intervención.

### HU-CON-02.7 — Consultar mis incidencias (RF-INC-07)
**Como** reportante, **quiero** consultar mis reportes y estados **para** hacer seguimiento.

Criterios de aceptación:
- El reportante ve solo sus incidencias.
- Conserje y Dirección acceden al conjunto según la matriz.
- La consulta muestra estado, prioridad, fechas y observación final cuando corresponda.

### HU-CON-02.8 — Filtrar incidencias (RF-INC-08)
**Como** Conserje o Dirección, **quiero** filtrar por estado, prioridad, instalación y fecha **para** gestionar el trabajo.

Criterios de aceptación:
- Cada filtro se puede aplicar solo o combinado con los demás.
- Los filtros no amplían la visibilidad autorizada del usuario.
- Resultados se ordenan por fecha/prioridad de forma clara.

### HU-CON-02.9 — Sincronizar estado de instalación (RF-INC-09)
**Como** sistema, **quiero** reflejar en la instalación una tarea que afecta disponibilidad y restablecerla al finalizar **para** que los módulos consulten datos consistentes.

Criterios de aceptación:
- Iniciar tarea afectante marca la instalación en mantenimiento.
- Cerrar la última tarea afectante pendiente permite restablecer disponibilidad.
- La integración no declara disponible un espacio si existe otra tarea afectante activa.

### HU-CON-02.10 — Avisar al reportante (RF-INC-10)
**Como** reportante, **quiero** recibir un aviso cuando cambie el estado de la incidencia **para** conocer el avance.

Criterios de aceptación:
- Cada transición válida de estado produce un aviso asociado al reportante.
- No se envía aviso si la acción no cambia estado.
- Canal de entrega depende del módulo Notificaciones (DEP-CON-05).

## EP-CON-03 — Reportes y sanciones disciplinarias

Objetivo: documentar faltas de forma confidencial, permitir revisión responsable y dar seguimiento a decisiones.

### HU-CON-03.1 — Registrar reporte (RF-DIS-01)
**Como** Profesor, Jefe de Casa, Prefecto, Conserje o Dirección, **quiero** registrar estudiante, tipo de falta, descripción, fecha y lugar **para** dejar constancia de una situación.

Criterios de aceptación:
- Estudiante debe existir y tener rol de estudiante; tipo de falta debe estar activo.
- Reportante se toma de la sesión; estado inicial es registrado.
- Incidencia por daño es vínculo opcional.

### HU-CON-03.2 — Administrar tipos de falta (RF-DIS-02)
**Como** Director o Subdirector, **quiero** administrar tipos y gravedad **para** clasificar reportes consistentemente.

Criterios de aceptación:
- Gravedades: leve, grave y muy grave.
- Tipo utilizado por reportes históricos no se elimina; se desactiva.
- Solo Dirección puede mantener el catálogo.

### HU-CON-03.3 — Revisar reporte (RF-DIS-03)
**Como** Jefe de Casa o Dirección, **quiero** aceptar o desestimar un reporte con motivo **para** documentar la decisión.

Criterios de aceptación:
- Solo un reporte registrado se puede revisar.
- Motivo obligatorio queda almacenado junto al actor y fecha de revisión.
- Reporte aceptado o desestimado no vuelve a estado registrado.

### HU-CON-03.4 — Asignar sanción (RF-DIS-04)
**Como** Jefe de Casa o Dirección, **quiero** asignar sanción a un reporte aceptado **para** hacer cumplir el reglamento.

Criterios de aceptación:
- No se asigna sanción a reporte registrado o desestimado.
- Tipos: amonestación, detención, descuento de puntos y suspensión.
- Leves: Jefe de Casa o Dirección; graves/muy graves: solo Dirección.

### HU-CON-03.5 — Descontar puntos (RF-DIS-05)
**Como** módulo Disciplina, **quiero** solicitar al módulo Puntos un descuento aprobado **para** mantener consistente el puntaje de la casa.

Criterios de aceptación:
- La solicitud identifica reporte, estudiante/casa, cantidad y actor autorizador.
- Reintentar la misma solicitud no duplica descuento.
- Permanece abierta hasta integrar el contrato de Puntos (DEP-CON-04).

### HU-CON-03.6 — Registrar cumplimiento (RF-DIS-06)
**Como** Jefe de Casa o Dirección, **quiero** marcar una sanción como cumplida **para** cerrar su seguimiento.

Criterios de aceptación:
- Estados: pendiente y cumplida.
- Se registra quién y cuándo completó la sanción.
- El historial conserva la sanción original.

### HU-CON-03.7 — Consultar historial autorizado (RF-DIS-07)
**Como** Jefe de Casa o Dirección, **quiero** consultar el historial disciplinario permitido **para** revisar antecedentes pertinentes.

Criterios de aceptación:
- Dirección accede al conjunto autorizado.
- Jefe de Casa consulta solo estudiantes de su casa asignada.
- La consulta respeta la confidencialidad en URL, listas, exportaciones y conteos.

### HU-CON-03.8 — Consultar mis reportes (RF-DIS-08)
**Como** estudiante, **quiero** consultar mis reportes y sanciones **para** conocer decisiones que me conciernen.

Criterios de aceptación:
- El estudiante ve exclusivamente reportes asociados a su propia identidad.
- No puede cambiar descripción, decisión ni sanción desde la consulta.
- Un acceso directo a un reporte ajeno no revela datos.

### HU-CON-03.9 — Vincular daño e incidencia (RF-DIS-09)
**Como** Conserje o Dirección, **quiero** vincular reporte disciplinario con incidencia de daño **para** mantener relacionados los registros.

Criterios de aceptación:
- Asociación es opcional y solo a una incidencia existente.
- Se conserva el historial de ambos registros.
- Roles sin acceso a uno de los registros no deducen su contenido por la relación.

### HU-CON-03.10 — Notificar decisiones disciplinarias (RF-DIS-10)
**Como** estudiante y Jefe de Casa, **quiero** recibir aviso de aceptación o sanción **para** conocer la decisión.

Criterios de aceptación:
- Aceptación notifica al estudiante y su Jefe de Casa asignado.
- Asignación de sanción notifica a ambos con el estado y enlace autorizado.
- El envío depende del servicio institucional Notificaciones (DEP-CON-05).

