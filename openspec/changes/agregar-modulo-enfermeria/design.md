## Context

Ver `proposal.md` (Why), `Context/modulos/enfermeria/1-requerimientos.md` (requerimientos) y `Context/modulos/enfermeria/2-epicas-historias-usuario.md` (épicas e HU) para el análisis completo. Estado actual del código relevante para este diseño:

- Hay una sola app Django, `Howarts_app`, con `models/` (un modelo por archivo, hoy solo `StudentProfile`: usuario + casa) y `controllers/` (solo un placeholder). Las vistas reales están en `views.py`.
- Los roles son grupos de Django; `ROLE_DATA` en `views.py` define el menú de cada grupo. El grupo `enfermero` ya existe y su menú ya lista "Enfermería", "Estudiantes", "Citas médicas" y "Reportes" sin páginas detrás.
- `settings.py`: SQLite en desarrollo, `USE_TZ = True`, `TIME_ZONE = 'UTC'`. PostgreSQL llega desde la rama `devops`.
- Plantillas con `base.html` (AdminLTE 4) y tema por casa del estudiante.
- No existen todavía la casa asignada al jefe de casa ni la relación profesor–estudiante. Las entrega el módulo 2 (*Estudiantes y permisos*); ver **Dependencias abiertas**.

## Goals / Non-Goals

**Goals:**
- Implementar las siete capacidades de `specs/enfermeria/` como una app aislada que se integre a `devops` sin tocar el código de otros módulos más allá del registro de la app, las URLs y el menú.
- Que la privacidad (RNF-ENF-01) se garantice en el servidor con un único punto de decisión de permisos, probado por rol.
- Que el inventario sea consistente bajo concurrencia (stock nunca negativo).

**Non-Goals:**
- Notificaciones por lechuza (módulo 10): solo se deja el punto de integración.
- API REST pública: el módulo se consume con vistas server-side; el módulo 12 recibe totales vía funciones de servicio.
- Cambiar `TIME_ZONE`, el login o los grupos existentes (responsabilidad de `devops` / plataforma base).

## Decisions

### D1. App Django nueva `hospital_wing`
Se crea la app `hospital_wing`, nombre sugerido en `Context/especificacion.md` §20, con sus propias carpetas `models/`, `controllers/`, `services/`, `templates/hospital_wing/`, `urls.py`, `migrations/` y `tests/`.
- *Alternativa*: meter los modelos en `Howarts_app/models/`. Se descarta porque mezclaría migraciones de varios módulos en la misma app y multiplicaría los conflictos al integrar ramas en paralelo (orden de integración 5, junto con Biblioteca, Quidditch, Conserjería y Admisiones).
- Se respeta la convención del proyecto: un modelo por archivo, clases en singular, exportadas en `models/__init__.py` (`models/README.md`), y controladores pequeños con `@login_required` (`controllers/README.md`).

### D2. Modelo de datos
Se adopta el modelo de la §7 del documento de requerimientos, con nombres de clase en singular: `HistoriaMedica` (1–1 con `StudentProfile`), `Cita`, `Atencion`, `AnotacionAtencion` (correcciones, ver D5), `Hospitalizacion`, `Medicamento`, `EntregaMedicamento`, `Incapacidad` y `AccesoHistoria`.
- Las entidades clínicas heredan de un modelo abstracto `RegistroClinico` con `creado_por`, `creado_en` (`auto_now_add`) y `actualizado_en` (`auto_now`), cubriendo RNF-ENF-02 en un solo lugar.
- Tipos y estados como `TextChoices` (tipo de atención, estado de cita, acción de auditoría).
- Restricciones en base de datos además de la validación del formulario: `CheckConstraint` para `stock >= 0`, `stock_minimo >= 0`, `fecha_fin >= fecha_inicio` en incapacidades y `fecha_alta >= fecha_ingreso`; `UniqueConstraint(condition=Q(fecha_alta__isnull=True))` por historia para impedir dos hospitalizaciones abiertas; `OneToOneField` de `Atencion` a `Cita` (una atención por cita).
- *Alternativa*: guardar la historia como un JSON por estudiante. Se descarta porque impide reportes por tipo/casa/periodo y restricciones de integridad.

### D3. Permisos centralizados en un servicio
Un único módulo `hospital_wing/services/permisos.py` traduce la matriz de la §3 a funciones (`puede_ver_historia(usuario, historia)`, `puede_gestionar(usuario)`, `ve_datos_clinicos(usuario)`, `filtrar_incapacidades_visibles(usuario, qs)`, …). Las vistas lo llaman y devuelven 403 (`PermissionDenied`) cuando la respuesta es negativa. El rol se obtiene de los grupos ya definidos en `ROLE_DATA`; no se crea rol nuevo.
- *Alternativa*: permisos de modelo de Django (`add_atencion`, …) asignados a grupos. Se descarta como mecanismo principal porque no expresan reglas por fila (solo su casa, solo su historia) y quedarían repartidos entre migraciones y vistas.
- Para la privacidad, los roles sin permiso clínico reciben *querysets proyectados* (`values()`/`only()` sin diagnóstico, síntomas ni tratamiento) o vistas específicas; la plantilla nunca recibe el dato para ocultarlo.

### D4. Ciclo de estados de citas en el servicio
Las transiciones válidas (solicitada→confirmada|cancelada, confirmada→atendida|cancelada) se definen en un diccionario en `services/citas.py`; toda transición pasa por una función que valida y lanza `ValidationError`. Marcar "atendida" crea la `Atencion` vinculada en la misma transacción y redirige a su formulario.
- *Alternativa*: librería de máquinas de estado (django-fsm). Se descarta: cuatro estados no justifican una dependencia nueva.

### D5. Atenciones inmutables con anotaciones
No hay vista ni acción de borrado para `Atencion`; en el admin de Django se deshabilita `has_delete_permission` y la edición de campos clínicos. Las correcciones se guardan como `AnotacionAtencion` (texto, autor, fecha) y se muestran bajo la atención original (RNF-ENF-03).
- *Alternativa*: versionado completo (django-simple-history). Se descarta por peso; la anotación cumple el requisito y es más simple de explicar.

### D6. Descuento de stock atómico
`services/medicamentos.py::entregar(atencion, medicamento, cantidad)` corre dentro de `transaction.atomic()`, bloquea la fila con `select_for_update()`, valida `cantidad <= stock` y descuenta con `F('stock') - cantidad`. El `CheckConstraint stock >= 0` es la última barrera. En SQLite el bloqueo es de base de datos completa (suficiente en desarrollo); en PostgreSQL es por fila.
- *Alternativa*: descontar en la vista sin bloqueo. Se descarta: dos entregas simultáneas podrían dejar stock negativo.
- La alerta de stock bajo se calcula al consultar (`stock <= stock_minimo`), sin tabla de alertas.

### D7. Auditoría append-only
`AccesoHistoria` se escribe solo desde el servicio que abre o guarda una historia (helper `registrar_acceso`). No hay vistas de edición ni borrado; en el admin se registra en solo lectura (`has_add/change/delete_permission = False`). Las consultas que terminan en 403 no registran datos clínicos.
- *Alternativa*: middleware genérico de auditoría. Se descarta: solo la historia médica requiere auditoría (RF-ENF-17).

### D8. Vigencia de incapacidades por consulta
"Vigente" se calcula con `fecha_inicio <= hoy <= fecha_fin` en la fecha local del colegio (`timezone.localdate()`), sin campo de estado ni tarea programada.

### D9. Reportes y dashboard
Reportes con agregaciones del ORM (`annotate`/`Count`/`Sum`, `TruncMonth`) filtrables por fechas y casa. El Subdirector y el módulo 12 usan una función `services/reportes.py::totales(...)` que devuelve solo números. El dashboard del Enfermero se arma desde `dashboard` en `views.py` incluyendo un bloque de la app cuando el rol es `enfermero` (cambio mínimo en código compartido).

### D10. Datos de ejemplo e integración con lechuzas
Datos de ejemplo con un comando `seed_enfermeria` (al estilo de `seed_users`), nunca en migraciones de esquema (RNF-ENF-05). Para el módulo 10 se define un hook `services/notificaciones.py::notificar(evento, estudiante, datos)` que hoy no hace nada y, cuando exista la función de envío de lechuzas, la invocará al confirmar una cita o emitir una incapacidad, sin incluir diagnósticos.

### D11. Visibilidad para jefe de casa y profesor
- El jefe de casa ve qué estudiantes de su casa están hospitalizados y desde cuándo, sin motivo, tipo ni diagnóstico (HU-ENF-03.4), y el profesor y el jefe de casa ven incapacidades vigentes sin diagnóstico (RF-ENF-15). Ambos reciben solo las proyecciones de D3.
- No se crea un rol "Sanador asistente": toda la gestión clínica queda en el grupo `enfermero` (§3 de `1-requerimientos.md`).

### D12. Contrato con el módulo 2 aislado en un punto
Lo que el módulo necesita de *Estudiantes y permisos* (ver **Dependencias abiertas**) se consume solo desde `services/permisos.py`, mediante dos funciones: `casa_de_jefe(usuario)` y `estudiantes_de_profesor(usuario)`. Mientras el módulo 2 no las respalde, las vistas que dependen de ellas no se publican y sus tareas quedan abiertas. No hay comportamiento provisional: no se muestran "todas las incapacidades" ni se adivina la casa del jefe.
- *Alternativa*: crear aquí campos propios (casa en el perfil del jefe, tabla profesor–estudiante). Se descarta porque duplicaría datos que son responsabilidad del módulo 2 y generaría conflictos de migraciones al integrar.

## Dependencias abiertas

Dependencias del módulo **Estudiantes y permisos** (módulo 2 *Estudiantes y profesores*, rama `feature/estudiantes-profesores`). Hoy el código base solo tiene `StudentProfile` (usuario + casa) y los grupos de `ROLE_DATA`. Todo lo que funciona con eso no está en esta tabla.

| ID | Qué se necesita del módulo 2 (contrato) | Requisitos afectados | Tareas afectadas | Estado |
|---|---|---|---|---|
| DEP-ENF-01 | Casa asignada a cada jefe de casa: dado un usuario del grupo `jefe_casa`, obtener la casa que dirige. | `enfermeria/atencion-hospitalizacion` → "Hospitalización visible para el jefe de casa sin motivo"; `enfermeria/incapacidades` → "Alcance de la consulta por profesor y jefe de casa" (parte del jefe de casa) | 13.1, 13.2, 13.3, 13.5, 13.6, 13.7 | Abierta |
| DEP-ENF-02 | Relación profesor–estudiante: dado un usuario del grupo `profesor`, obtener los estudiantes que tiene asignados. | `enfermeria/incapacidades` → "Alcance de la consulta por profesor y jefe de casa" (parte del profesor) | 13.4, 13.5, 13.6, 13.7 | Abierta |

Una dependencia se cierra cuando el módulo 2 está integrado en `devops` con ese contrato. Entonces se completan sus tareas del grupo 13 de `tasks.md` y se quita la marca "Dependencia abierta" del requisito.

## Risks / Trade-offs

- [Dato clínico filtrado por una plantilla nueva que use el queryset completo] → Toda vista para roles no clínicos usa las funciones de proyección de D3 y hay pruebas que buscan el texto del diagnóstico en el HTML de cada rol.
- [El módulo 2 no entrega a tiempo la casa del jefe o la relación profesor–estudiante] → Los requisitos afectados quedan abiertos y fuera del primer PR. El resto del módulo funciona solo y el contrato está aislado en `services/permisos.py` (D12).
- [Conflictos al integrar con otras ramas por cambios en `settings.py`, `urls.py` y `views.py`] → Cambios mínimos y de una línea (registrar app, `include`, enlaces del menú); rebase con `devops` antes del PR.
- [SQLite no bloquea por fila] → Aceptable en desarrollo; las pruebas de concurrencia se documentan para correr también en PostgreSQL de `devops`.
- [`TIME_ZONE = 'UTC'` muestra horas de citas desfasadas] → Se usa `timezone.localdate()` / `localtime()`; el ajuste de zona del colegio queda para `devops`.
- [Datos médicos reales en entornos compartidos] → Solo datos ficticios del seed; el README del módulo lo advierte.

## Migration Plan

1. Crear la app `hospital_wing`, registrarla en `INSTALLED_APPS` e incluir `hospital_wing.urls` bajo `/enfermeria/`.
2. `makemigrations hospital_wing` genera la migración inicial (solo tablas nuevas, sin tocar las existentes).
3. `migrate` en local; `seed_enfermeria` para datos de ejemplo.
4. Actualizar enlaces del menú del grupo `enfermero` en `ROLE_DATA`.
5. PR `feature/enfermeria` → `devops` con migraciones, pruebas y README del módulo.
- **Rollback**: `migrate hospital_wing zero` y quitar la app de `INSTALLED_APPS`/`urls.py`; no hay cambios de esquema en otras apps.

## Open Questions

- Falta el usuario de GitHub de Santiago Cardona (aparece como "amigo jose" en la hoja de asignación) para asignarle los PR y revisiones.
