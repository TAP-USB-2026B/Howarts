## Why

El módulo 9 necesita un contrato compartido para consultar instalaciones, atender incidencias y registrar decisiones disciplinarias. La asignación documenta los RF y reglas del módulo, pero el repositorio aún no tiene una especificación OpenSpec de estas capacidades. Este cambio convierte el contexto y las historias de usuario en requisitos con escenarios verificables antes de programar.

Los requerimientos de origen y la trazabilidad están en [`Context/modulos/conserjeria/1-requerimientos.md`](../../../Context/modulos/conserjeria/1-requerimientos.md) y [`2-epicas-historias-usuario.md`](../../../Context/modulos/conserjeria/2-epicas-historias-usuario.md).

## What Changes

- Catálogo de instalaciones con estado, motivo, reapertura estimada, búsqueda, desactivación con historial y disponibilidad para consumidores (EP-CON-01; RF-INS-01 a 07).
- Reportes de incidencias, prioridad, tareas vinculadas y preventivas, transiciones no reabribles, filtros y avisos al reportante (EP-CON-02; RF-INC-01 a 10).
- Catálogo de faltas, reportes confidenciales, revisión con motivo, sanciones por gravedad, cumplimiento, historial y notificaciones (EP-CON-03; RF-DIS-01 a 10).
- Matriz de acceso por los grupos existentes y validación de privacidad en el servidor (RNF-CON-01 a 04).
- Contratos con Permisos/Estudiantes, Eventos, Puntos y Notificaciones, marcando dependencias que aún no están integradas.
- No hay cambios de autenticación, grupos ni datos existentes en esta fase de análisis; no se realizan cambios de código.

## Capabilities

### New Capabilities

- `conserjeria/instalaciones`: catálogo, estados, historial y consulta de disponibilidad.
- `conserjeria/incidencias-mantenimiento`: incidencias y tareas preventivas/correctivas.
- `conserjeria/disciplina`: reportes, revisión, sanciones, cumplimiento e historial.
- `conserjeria/control-acceso`: matriz RBAC, confidencialidad y alcance por casa/propietario.

### Modified Capabilities

<!-- Ninguna: son capacidades nuevas. -->

## Impact

- **Código futuro:** apps Django `concierge` y `discipline`, sugeridas por `Context/especificacion.md`; rutas bajo `/conserjeria/` y `/disciplina/` o una URL de módulo común a decidir en design. Este cambio solo agrega documentación.
- **Datos futuros:** instalación, incidencia, tarea, tipo de falta, reporte y sanción, enlazados al usuario y `StudentProfile` existentes donde corresponda.
- **Dependencias abiertas:** permisos y casa del Jefe de Casa; identidad/casa de estudiantes; consulta de disponibilidad de Eventos; descuento de Puntos; servicio de Notificaciones. Ver `design.md` y el grupo 8 de `tasks.md`.
- **Integración prevista:** rama `feature/conserjeria-instalaciones` → PR a `devops`, orden 5.
