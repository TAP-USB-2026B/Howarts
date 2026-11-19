# Diseño técnico — Módulo 9 Conserjería, instalaciones y disciplina

## Contexto del sistema

- Base esperada: rama `devops`; entrega documental `feature/conserjeria-instalaciones` → PR a `devops`.
- Proyecto Django con autenticación y grupos existentes; `Context/especificacion.md` sugiere apps `concierge` y `discipline`.
- Persistencia/configuración se toma de la rama base integrada al implementar; no se fijan detalles que dependan de ramas aún no integradas.
- El layout existente usa `base.html`, AdminLTE/Bootstrap y tema Hogwarts.
- `StudentProfile.house` existe en la versión de contexto; la asignación de casa del Jefe de Casa está identificada como dependencia.

## Goals / Non-Goals

**Goals:** especificar catálogo de instalaciones, incidencias/tareas y disciplina con reglas verificables; separar responsabilidades por capacidad; definir contratos de integración y marcar dependencias abiertas.

**Non-Goals:** implementar código en esta entrega; reemplazar login/RBAC; crear reservas de eventos; apropiarse del módulo Puntos; enviar mensajes directamente por lechuza/correo; borrar información histórica.

## Decisiones

### D1. Capacidades en módulos Django de dominio
Se propone separar `concierge` (instalaciones, incidencias, mantenimiento) y `discipline` (tipos, reportes, sanciones), manteniendo un monolito modular. La decisión sigue `Context/especificacion.md` §20 y permite que cada rama de módulo integre sus URLs/modelos de forma acotada.

### D2. Lenguaje y entidades
El lenguaje ubicuo usa Instalación, Incidencia, Tarea de mantenimiento, Tipo de falta, Reporte disciplinario y Sanción. Instalación tiene vida independiente y las relaciones históricas usan protección/baja lógica. El reporte disciplinario conserva la identidad de estudiante y autor, tipo, fecha/lugar, decisión y sanción.

### D3. Estados terminales
Incidencia cerrada no se reabre; reporte aceptado/desestimado no vuelve a registrado; sanción pendiente puede quedar cumplida. Recurrencias crean registros nuevos. Las correcciones quedan como anotación/estado auditado, no como eliminación.

### D4. Permisos centralizados
Las vistas consultan una política de acceso única por grupo/rol y aplican filtro de fila antes de leer datos disciplinarios. Dirección puede ver globalmente; Jefe de Casa solo su casa; estudiante solo sus propios reportes. Las capacidades externas (casa del Jefe, relación estudiante-casa) se encapsulan detrás de contratos del módulo Permisos/Estudiantes.

### D5. Disponibilidad consultable, reservas externas
Concierge define consulta `disponible(instalacion, momento)`. Eventos conserva calendario, conflictos y reservas y consulta dicha función antes de programar. El cambio de estado por mantenimiento debe considerar todas las tareas afectantes pendientes.

### D6. Puntos y notificaciones como servicios externos
Discipline solicita descuentos solo después de sanción válida, con clave idempotente basada en reporte/sanción. No calcula puntos internamente. Cambios de estado y decisiones emiten eventos con destinatarios; Notificaciones decide canal y entrega. Ambos contratos se cierran con sus responsables.

### D7. No borrar historial
Desactivar instalación/tipo mantiene referencias; cerrar reporte/tarea cambia estado y fechas. Acceso de administración debe respetar la misma política de no borrado físico.

## Datos y límites

- **concierge:** Facility, Incident, MaintenanceTask y transiciones de estado; contrato de disponibilidad.
- **discipline:** OffenseType, DisciplineReport, Sanction y decisiones/cumplimiento.
- **identity/permissions:** usuario y grupos existentes; `StudentProfile` y asignación de casa provienen de Estudiantes/Permisos.
- **consumidores:** Eventos consulta disponibilidad; Puntos recibe descuento; Notificaciones recibe evento; reportes/dashboard puede consumir métricas agregadas sin ampliar permisos.

## Dependencias abiertas

| ID | Contrato pendiente | Requisitos afectados | Criterio de cierre |
|---|---|---|---|
| DEP-CON-01 | Roles/permisos institucionales | Matriz de escritura/lectura | Integrar grupos y política RBAC acordados |
| DEP-CON-02 | Identidad/casa estudiante y casa del Jefe | Reporte, historial por casa y destinatarios | Poder resolver de forma canónica estudiante-casa y jefe-casa |
| DEP-CON-03 | Disponibilidad consultada por Eventos | RF-INS-07, RF-INC-09 | Eventos consume consulta con fecha/hora y pruebas de conflicto |
| DEP-CON-04 | Descuento Puntos idempotente | RF-DIS-05 | API acepta clave de idempotencia y confirma transacción |
| DEP-CON-05 | Servicio de notificaciones | RF-INC-10, RF-DIS-10 | Acordar evento, destinatarios, canal y fallo/reintento |

## Riesgos / Trade-offs

- **No existe asignación institucional del Jefe en el contexto base:** el alcance por casa no puede derivarse de un nombre/grupo; no liberar esa vista sin DEP-CON-02.
- **Estado de instalación compartido con mantenimiento:** varias tareas pueden afectar el mismo espacio; disponibilidad debe agregarse, no restablecerse al cerrar la primera.
- **Sanción y puntos en módulos distintos:** sin idempotencia se duplicaría descuento al reintentar; dejar RF-DIS-05 abierto hasta contrato.
- **Confidencialidad disciplinaria:** ocultar solo botones no sirve; revisar endpoints, búsquedas, conteos, exportaciones y administración.
- **Nombres localizados frente a claves de código:** persistir claves estables y traducir etiquetas para evitar que cambios de idioma alteren estados.

## Plan de migración futuro

1. Crear apps y modelos en ramas coordinadas, sin cambiar tablas de módulos ajenos.
2. Generar migraciones en la base ya integrada de `devops` y revisar dependencias de usuario/perfil.
3. Implementar política de acceso y transiciones antes de exponer formularios.
4. Conectar disponibilidad, puntos y notificaciones al cerrar las dependencias.
5. Desplegar sin datos disciplinarios ficticios; cargar instalaciones/catálogo mediante seed autorizado.
6. **Rollback:** retirar rutas/apps solo después de respaldar datos; no borrar registros operativos.
