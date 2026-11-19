# Tareas del módulo 9: Conserjería, instalaciones y disciplina

## 1. Contratos y permisos

- [ ] 1.1 Confirmar grupos/roles, acciones y respuestas 403 con responsables de Permisos.
- [ ] 1.2 Definir consultas `casa_de_jefe(usuario)` y `casa_de_estudiante(usuario)` con Estudiantes/Permisos.
- [ ] 1.3 Definir eventos y destinatarios de notificación para incidencias y disciplina.
- [ ] 1.4 Definir consulta de disponibilidad con Eventos (instalación, fecha/hora, estado).
- [ ] 1.5 Definir API de descuento de Puntos con idempotencia y comprobante de transacción.

## 2. Estructura y datos

- [ ] 2.1 Crear app `concierge` y registrar sus URLs bajo la ruta acordada.
- [ ] 2.2 Crear app `discipline` y registrar sus URLs bajo la ruta acordada.
- [ ] 2.3 Modelar instalación, incidencia y tarea con claves/estados estables y relaciones protegidas.
- [ ] 2.4 Modelar catálogo de falta, reporte disciplinario y sanción con estados y fechas de decisión/cumplimiento.
- [ ] 2.5 Crear migraciones sin alterar modelos de otras apps; validar con la base integrada en `devops`.
- [ ] 2.6 Crear seed de instalaciones y tipos de falta de demostración, sin reportes personales ficticios.

## 3. Política de acceso y reglas

- [ ] 3.1 Implementar política RBAC centralizada con grupos existentes.
- [ ] 3.2 Filtrar reportes disciplinarios por rol, estudiante propio y casa asignada antes de serializar.
- [ ] 3.3 Implementar transiciones terminales para incidencia/reporte y estados de tarea/sanción.
- [ ] 3.4 Validar autoridad de sanción según gravedad y aceptación del reporte.
- [ ] 3.5 Deshabilitar borrado físico de entidades con historial.

## 4. Instalaciones

- [ ] 4.1 Crear y editar catálogo para Dirección con validaciones de nombre/capacidad.
- [ ] 4.2 Implementar desactivación lógica con referencias históricas preservadas.
- [ ] 4.3 Implementar listado, búsqueda por nombre/tipo/ubicación/estado.
- [ ] 4.4 Implementar cambio de estado con motivo y reapertura estimada según rol.
- [ ] 4.5 Implementar historial de tareas completadas y contrato de disponibilidad para Eventos.

## 5. Incidencias y mantenimiento

- [ ] 5.1 Crear formulario de incidencia para todos los roles autenticados.
- [ ] 5.2 Implementar vistas de reportante y de gestores con filtros de RF-INC-08.
- [ ] 5.3 Implementar ajuste de prioridad por Conserje/Dirección.
- [ ] 5.4 Crear/asignar tareas correctivas y preventivas.
- [ ] 5.5 Implementar transiciones de tareas; exigir responsable/observación al completar.
- [ ] 5.6 Implementar cierre terminal con observación y evento de aviso al reportante.
- [ ] 5.7 Agregar disponibilidad por tareas afectantes concurrentes.

## 6. Disciplina

- [ ] 6.1 Crear y desactivar tipos de falta con gravedad.
- [ ] 6.2 Registrar reportes con estudiante, autor, fecha, lugar, descripción e incidencia opcional.
- [ ] 6.3 Implementar decisión única (aceptar/desestimar) con motivo.
- [ ] 6.4 Implementar sanciones a reportes aceptados con restricción por gravedad e integración a Puntos.
- [ ] 6.5 Implementar cumplimiento de sanciones y avisos al estudiante/Jefe de Casa.
- [ ] 6.6 Implementar historial disciplinario con alcance por rol/casa.

## 7. Interfaz y reportes

- [ ] 7.1 Crear pantallas adaptables en español que extiendan `base.html`/AdminLTE existente.
- [ ] 7.2 Añadir rutas reales a menú/dashboard solo para roles autorizados.
- [ ] 7.3 Implementar resumen de instalaciones, incidencias y reportes con métricas autorizadas.
- [ ] 7.4 Mostrar disponibilidad e historial sin exponer datos disciplinarios a otros módulos.

## 8. Verificación e integración

- [ ] 8.1 Pruebas de RBAC, filtros de datos privados y acceso directo por URL.
- [ ] 8.2 Pruebas de transiciones terminales, motivo de cierre, observación y responsable.
- [ ] 8.3 Pruebas de agregación de tareas que afectan disponibilidad.
- [ ] 8.4 Pruebas de límites de sanción por gravedad y reporte aceptado.
- [ ] 8.5 Pruebas de idempotencia de descuentos y notificaciones tras integrar servicios.
- [ ] 8.6 Ejecutar `openspec validate agregar-modulo-conserjeria --strict` y acordar PR a `devops`.

## 9. Abiertas — dependen de otros módulos

> Mantener abiertas hasta integrar los contratos anotados en `design.md`.

- [ ] 9.1 [DEP-CON-01] Integrar política RBAC institucional y validar matriz.
- [ ] 9.2 [DEP-CON-02] Resolver casa del estudiante y casa del Jefe para reportes disciplinarios.
- [ ] 9.3 [DEP-CON-03] Conectar consulta de disponibilidad con Eventos.
- [ ] 9.4 [DEP-CON-04] Conectar sanción de puntos con API idempotente de Puntos.
- [ ] 9.5 [DEP-CON-05] Conectar eventos del módulo a Notificaciones y confirmar destinatarios.
