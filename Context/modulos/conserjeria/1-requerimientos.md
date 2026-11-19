# Módulo 9 — Requerimientos de Conserjería, instalaciones y disciplina

> Fuente primaria del alcance: documento asignado **Conserjería, Instalaciones y Disciplinaa.md**. Los RF conservan sus identificadores para trazabilidad. Los RNF se derivan de `Context/UX-es.md`, `Context/especificacion.md`, `Context/entorno.md` y las reglas de negocio del módulo.

## 1. Ficha del módulo

| Campo | Valor |
|---|---|
| Rama | `feature/conserjeria-instalaciones`, creada desde `devops` |
| PR destino | `devops` |
| Áreas | Instalaciones; incidencias y mantenimiento; disciplina |
| Dependencias declaradas | Permisos, estudiantes y eventos |
| Orden de integración | 5 |
| Fase MVP | Fase 2 (Conserjería), con requerimientos disciplinarios transversales |
| Apps Django sugeridas por `Context/especificacion.md` | `concierge` y `discipline` |
| Responsable / colaboradores de la asignación | Es-moran / Miguel Ángel, Nicolas Navarro |

## 2. Contexto consolidado y alcance

El módulo conserva el catálogo de espacios del castillo y su disponibilidad; permite reportar y atender novedades mediante incidencias y tareas; y mantiene reportes disciplinarios, revisión y sanciones. Se reutilizan autenticación y grupos del sistema. No crea un sistema alternativo de usuarios, puntos, estudiantes, eventos ni notificaciones.

### Incluye

- Alta, edición, desactivación, búsqueda y consulta de instalaciones, su estado y su historial de mantenimiento.
- Registro y seguimiento de incidencias por instalación, priorización, cierre irreversible, asignación de tareas y mantenimiento preventivo.
- Catálogo de faltas, reportes confidenciales, revisión, sanciones y cumplimiento.
- Contratos de consulta de disponibilidad y notificación para integrarse con otros módulos.

### No incluye

- Autenticación ni definición de roles paralelos a los grupos del sistema.
- Gestión de reservas o calendario de eventos; Eventos consulta disponibilidad.
- Cálculo ni propiedad del puntaje de las casas; Puntos recibe los descuentos autorizados.
- Envío de lechuzas/correo; Notificaciones entrega los avisos del módulo.

## 3. Metodologías y principios del proyecto

El contexto general pide **Domain-Driven Design (DDD)**, **Clean Architecture**, arquitectura modular y desarrollo guiado por especificaciones. Este análisis los aplica así:

1. **Desarrollo guiado por especificaciones:** cada RF se rastrea a una HU, escenarios OpenSpec y tareas.
2. **DDD:** lenguaje ubicuo y límites de capacidad explícitos: Instalaciones, Incidencias y mantenimiento, Disciplina.
3. **Clean Architecture:** separar dominio/reglas, casos de uso, acceso HTTP y presentación; los contratos de integración quedan aislados.
4. **Monolito modular:** nuevas capacidades Django (`concierge` y `discipline`) integradas sin cambiar autenticación, `StudentProfile` ni módulos ajenos.
5. **RBAC y mínimo privilegio:** autorización en servidor, consultas confidenciales filtradas por actor y alcance.
6. **Integración incremental:** dependencias sin contrato implementado quedan marcadas abiertas en requisitos, diseño y tareas.

Los documentos de contexto no exigen Scrum, Kanban ni TDD; por eso no se presentan como metodología obligatoria.

## 4. Roles y permisos

| Rol | Instalaciones | Incidencias y mantenimiento | Disciplina |
|---|---|---|---|
| Conserje (`conserje`) | Cambia estado, consulta historial | Gestiona, prioriza, asigna y cierra | Registra reportes |
| Director (`director`) / Subdirector (`subdirector`) | Crean, editan, autorizan cierres, consultan estadísticas | Ven todo | Revisan y asignan sanciones |
| Jefe de Casa (`jefe_casa`) | Consulta | Reporta | Registra, revisa y consulta su casa |
| Profesor (`profesor`) | Consulta | Reporta | Registra reportes |
| Prefecto (`prefecto`) | Consulta | Reporta | Registra reportes |
| Capitán de Quidditch | Consulta | Reporta | No participa |
| Estudiante (`estudiante`) | Consulta | Reporta y ve los propios | Consulta sus propios reportes |

La casa asignada al Jefe y la identidad/casa del estudiante dependen del módulo Estudiantes y Permisos. La autorización por casa queda abierta mientras no exista el contrato institucional.

## 5. Requerimientos funcionales

Prioridad: **Alta** = indispensable; **Media** = importante; **Baja** = deseable.

### 5.1 Instalaciones

| ID | Requerimiento | Rol | Prioridad |
|---|---|---|---|
| RF-INS-01 | Registrar una instalación con nombre, tipo, ubicación y capacidad. | Director, Subdirector | Alta |
| RF-INS-02 | Editar y desactivar una instalación sin borrar su historial. | Director, Subdirector | Media |
| RF-INS-03 | Listar y buscar por nombre, tipo, ubicación y estado. | Todos | Alta |
| RF-INS-04 | Cambiar estado (disponible, en mantenimiento, cerrada) indicando motivo. | Conserje, Director, Subdirector | Alta |
| RF-INS-05 | Cerrar temporalmente con fecha estimada de reapertura. | Director, Subdirector | Media |
| RF-INS-06 | Consultar historial de mantenimiento formado por tareas cerradas. | Conserje, Director, Subdirector | Media |
| RF-INS-07 | Ofrecer a otros módulos consulta de disponibilidad en un momento dado. | Sistema | Alta |

### 5.2 Incidencias y mantenimiento

| ID | Requerimiento | Rol | Prioridad |
|---|---|---|---|
| RF-INC-01 | Reportar incidencia con instalación, descripción y urgencia percibida. | Todos los roles autenticados | Alta |
| RF-INC-02 | Definir o ajustar prioridad (baja, media, alta, urgente). | Conserje | Alta |
| RF-INC-03 | Crear y asignar tarea de mantenimiento/limpieza vinculada a incidencia. | Conserje | Alta |
| RF-INC-04 | Cambiar estado de tarea (pendiente, en curso, completada) con observaciones. | Conserje | Alta |
| RF-INC-05 | Cerrar incidencia con observación final; cerrada no se reabre. | Conserje | Alta |
| RF-INC-06 | Programar mantenimiento preventivo sin incidencia previa. | Conserje | Media |
| RF-INC-07 | Consultar incidencias propias y su estado. | Todos los reportantes | Media |
| RF-INC-08 | Listar/filtrar incidencias por estado, prioridad, instalación y fecha. | Conserje, Director, Subdirector | Alta |
| RF-INC-09 | Marcar no disponible instalación afectada por tarea y restablecerla al cerrar la tarea. | Sistema | Media |
| RF-INC-10 | Notificar al reportante cada cambio de estado de su incidencia. | Sistema | Media |

### 5.3 Disciplina

| ID | Requerimiento | Rol | Prioridad |
|---|---|---|---|
| RF-DIS-01 | Registrar reporte sobre estudiante con tipo, descripción, fecha y lugar. | Profesor, Jefe de Casa, Prefecto, Conserje, Dirección | Alta |
| RF-DIS-02 | Mantener catálogo de tipos de falta y gravedad (leve, grave, muy grave). | Director, Subdirector | Media |
| RF-DIS-03 | Jefe de Casa o Dirección acepta/desestima reporte con motivo. | Jefe de Casa, Director, Subdirector | Alta |
| RF-DIS-04 | Asignar sanción a reporte aceptado: amonestación, detención, descuento de puntos o suspensión. | Jefe de Casa, Director, Subdirector | Alta |
| RF-DIS-05 | Solicitar al módulo Puntos el descuento cuando la sanción incluya puntos. | Sistema | Media |
| RF-DIS-06 | Registrar cumplimiento de sanción (pendiente, cumplida). | Jefe de Casa, Director, Subdirector | Media |
| RF-DIS-07 | Mostrar historial disciplinario del estudiante. | Jefe de Casa, Director, Subdirector | Alta |
| RF-DIS-08 | Permitir al estudiante consultar sus reportes y sanciones. | Estudiante | Media |
| RF-DIS-09 | Vincular reporte disciplinario con incidencia de daño. | Conserje, Director, Subdirector | Baja |
| RF-DIS-10 | Notificar al estudiante y Jefe de Casa al aceptar reporte o asignar sanción. | Sistema | Media |

## 6. Reglas de negocio

1. Toda incidencia pertenece a una instalación y tiene prioridad.
2. Solo Conserje o Dirección cambian manualmente el estado de una instalación.
3. Instalación cerrada o en mantenimiento se informa como no disponible a los consumidores.
4. Incidencia o reporte cerrado/revisado no se reabre; recurrencias generan registro nuevo.
5. Completar tarea requiere responsable y observación.
6. Reporte disciplinario se refiere a estudiante existente y tipo del catálogo activo.
7. Solo reporte aceptado recibe sanción.
8. Faltas leves las sanciona Jefe de Casa o Dirección; graves/muy graves, solo Dirección.
9. Reportes disciplinarios son confidenciales: roles autorizados y estudiante involucrado según alcance.
10. Reportes y sanciones no se borran; se conserva historial y cambia estado.

## 7. Requerimientos no funcionales propuestos

> RNF derivados para hacer verificable el análisis; no son una cita literal de la tabla RF del documento asignado.

| ID | Requerimiento |
|---|---|
| RNF-CON-01 | Todas las rutas privadas requieren sesión y autorización servidor por rol; ocultar botones no es autorización. |
| RNF-CON-02 | Las consultas disciplinarias filtran datos antes de serializar/renderizar; no exponen reportes ajenos. |
| RNF-CON-03 | Instalaciones, incidencias, tareas, reportes y sanciones conservan trazabilidad; no se eliminan físicamente desde la app. |
| RNF-CON-04 | Validar transiciones, asociaciones y permisos en casos de uso/modelo, además de la interfaz. |
| RNF-CON-05 | La UI usa el layout del sistema, textos en español, controles accesibles y diseño adaptable. |
| RNF-CON-06 | Consultas de disponibilidad y notificaciones tienen contratos explícitos e idempotentes al integrarse. |

## 8. Datos y relaciones

| Entidad | Datos principales | Estados / relaciones |
|---|---|---|
| Instalación | nombre, tipo, ubicación, capacidad, motivo, reapertura | disponible / mantenimiento / cerrada; tiene incidencias y tareas |
| Incidencia | instalación, reportante, descripción, urgencia, prioridad, fechas, cierre | abierta / en atención / cerrada |
| Tarea de mantenimiento | incidencia opcional, instalación, responsable, fecha, observaciones | pendiente / en curso / completada |
| Tipo de falta | nombre, descripción, gravedad, activo | leve / grave / muy grave |
| Reporte disciplinario | estudiante, tipo, reportante, descripción, fecha, lugar, incidencia opcional | registrado / aceptado / desestimado |
| Sanción | reporte, tipo, detalle, puntos, fecha límite | pendiente / cumplida |

## 9. Dependencias y preguntas abiertas

- **Permisos:** confirmación de grupos y asignación de casa de Jefe de Casa (DEP-CON-01).
- **Estudiantes:** fuente canónica de identidad, casa y pertenencia del estudiante (DEP-CON-02).
- **Eventos:** forma de consumir disponibilidad y precedencia temporal de reservas (DEP-CON-03).
- **Puntos:** contrato/idempotencia para aplicar una sola vez descuento aprobado (DEP-CON-04).
- **Notificaciones:** servicio y destinatarios de avisos de estado/revisión/sanción (DEP-CON-05).
- ¿Qué rol puede autorizar cierres de una instalación y quién declara completada la tarea, si no es el Conserje?
- ¿Qué unidad maneja reapertura: fecha estimada informativa o reapertura automática?
