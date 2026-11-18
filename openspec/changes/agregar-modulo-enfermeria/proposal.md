## Why

SIG-Hogwarts no tiene hoy ningún registro de salud: la enfermería del castillo (Madame Pomfrey) no puede llevar historias médicas, agendar citas, controlar pociones ni justificar ausencias, y los profesores no tienen cómo saber si un estudiante está incapacitado. El módulo 8 está en la Fase 2 del MVP (`Context/especificacion.md` §21) y su análisis ya está hecho en `Context/modulos/enfermeria/1-requerimientos.md` (requerimientos) y `Context/modulos/enfermeria/2-epicas-historias-usuario.md` (épicas e historias de usuario), ambos de Santiago Cardona; este cambio lo convierte en especificaciones verificables antes de programar.

## What Changes

- Historia médica única por estudiante, editable solo por el Enfermero y consultable en modo lectura por el propio estudiante, con registro de cada acceso (EP-ENF-01; RF-ENF-01 a 03, RF-ENF-17).
- Citas con la enfermería y su ciclo de estados solicitada → confirmada → atendida, o cancelada (EP-ENF-02; RF-ENF-04 a 06).
- Registro de atenciones (lesiones, maldiciones, enfermedades, accidentes de Quidditch), urgencias sin cita y hospitalizaciones con ingreso y alta; las atenciones no se borran, se corrigen con anotaciones (EP-ENF-03; RF-ENF-07 a 10; RNF-ENF-03).
- Catálogo e inventario de medicamentos y pociones, entregas ligadas a una atención con descuento automático de stock y aviso de stock mínimo (EP-ENF-04; RF-ENF-11 a 13).
- Incapacidades (excusas médicas) visibles sin diagnóstico para el profesor (solo sus estudiantes) y el jefe de casa (solo su casa) (EP-ENF-05; RF-ENF-14, RF-ENF-15).
- Dashboard del Enfermero, reportes para la dirección y consulta de la auditoría (EP-ENF-06; RF-ENF-16 a 18).
- Control de acceso por rol con los grupos existentes de `ROLE_DATA`, privacidad validada en el servidor y trazabilidad de autor y fechas (§3; RNF-ENF-01, RNF-ENF-02).
- Sin cambios incompatibles (**no BREAKING**): no se modifica el login, los grupos ni `StudentProfile`.

## Capabilities

### New Capabilities

- `enfermeria/historia-medica`: historia médica por estudiante (datos de salud, consulta, edición y registro de accesos).
- `enfermeria/citas`: solicitud, agenda y ciclo de estados de las citas médicas.
- `enfermeria/atencion-hospitalizacion`: registro de atenciones, urgencias, anotaciones de corrección y hospitalizaciones con alta.
- `enfermeria/medicamentos`: catálogo e inventario de medicamentos y pociones, entregas y alertas de stock.
- `enfermeria/incapacidades`: emisión de incapacidades y su consulta sin diagnóstico por profesores, jefes de casa y estudiantes.
- `enfermeria/reportes-auditoria`: dashboard del Enfermero, reportes agregados y consulta del registro de auditoría.
- `enfermeria/control-acceso`: matriz de permisos por rol, privacidad de datos clínicos y trazabilidad de autor y fechas.

### Modified Capabilities

<!-- Ninguna: es la primera especificación del proyecto en OpenSpec. -->

## Impact

- **Código**: nueva app Django `hospital_wing` (modelos, controladores, URLs, plantillas, pruebas y migraciones); registro en `INSTALLED_APPS` y en `urls.py`; enlaces del menú del grupo `enfermero` en `ROLE_DATA` ("Enfermería", "Citas médicas", "Reportes").
- **Datos**: ocho entidades nuevas (historia médica, cita, atención, hospitalización, medicamento, entrega de medicamento, incapacidad, acceso a historia) relacionadas con `StudentProfile` y el usuario de Django. Datos de ejemplo mediante comando de seed, nunca datos médicos reales.
- **Dependencias abiertas**: el módulo depende de **Estudiantes y permisos** (módulo 2 *Estudiantes y profesores*, rama `feature/estudiantes-profesores`). Necesita la casa asignada a cada jefe de casa (DEP-ENF-01) y la relación profesor–estudiante (DEP-ENF-02). Hay dos requisitos que quedan **abiertos** hasta que ese módulo los entregue: la vista de hospitalizados del jefe de casa y el alcance de las incapacidades para profesor y jefe de casa. Ver `design.md` → Dependencias abiertas y el grupo 13 de `tasks.md`.
- **Otras integraciones**: módulo 10 (Eventos y comunicaciones) como punto de integración futuro para avisos por lechuza; módulo 12 (Dashboard) consume solo totales; módulo 7 (Quidditch) usa el tipo "accidente de Quidditch" y puede consultar incapacidades vigentes.
- **Integración**: rama `feature/enfermeria` → PR a `devops`, orden de integración 5.
