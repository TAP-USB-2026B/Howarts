# Módulo 8 — Enfermería y atención médica

> Requerimientos del módulo de Enfermería de SIG-Hogwarts.
> Inspirado en la enfermería del castillo dirigida por Madame Pomfrey.

## 1. Ficha del módulo

| Campo | Valor |
|---|---|
| Rama | `feature/enfermeria` (creada desde `devops`) |
| PR destino | `devops` |
| Responsable principal (P) | amigo jose |
| Colaborador (C) | Jose |
| Dependencias | Estudiantes (`StudentProfile`) y permisos existentes (grupos de Django, `ROLE_DATA`) |
| Orden de integración | 5 (en paralelo con Biblioteca, Quidditch, Conserjería y Admisiones) |
| Fase del MVP | Fase 2 (`Context/especificacion.md` §21) |
| App Django sugerida | `hospital_wing` (`Context/especificacion.md` §20) |

Fuentes: `Asignacion_Modulos_SIG-Hogwarts.xlsx` (hojas "Asignación" y "Módulos"), `Context/modulos.md` §8, `Context/especificacion.md` §5 y §16, `Context/entorno.md` (Enfermería) y el código actual (`views.py`, `models/student.py`).

## 2. Alcance

### Incluye

- Historia médica de cada estudiante.
- Citas con la enfermería.
- Registro de atenciones: lesiones, maldiciones, enfermedades y tratamientos.
- Hospitalizaciones con ingreso y alta.
- Catálogo e inventario de medicamentos y pociones.
- Incapacidades (excusas médicas).
- Reportes para el Enfermero y la dirección.
- Auditoría de quién consulta la información médica.

### No incluye

- Autenticación o un nuevo sistema de roles: se reutiliza el login y los grupos actuales.
- Facturación o seguros médicos.
- Notificaciones por lechuza: las da el módulo 10 (Eventos y comunicaciones). Aquí solo se deja el punto de integración (sección 7).
- Datos médicos reales: solo datos de ejemplo para desarrollo.

## 3. Roles y permisos

Se usan los grupos ya definidos en `ROLE_DATA` (`Howarts_app/Howarts_app/views.py`). El grupo `enfermero` ya existe y ya tiene en su menú "Enfermería", "Estudiantes", "Citas médicas" y "Reportes".

| Rol (grupo) | Puede hacer |
|---|---|
| `enfermero` | Todo el módulo: historias, citas, atenciones, hospitalizaciones, medicamentos, incapacidades y reportes. |
| `director` | Consultar historias, atenciones y reportes. No edita registros clínicos. |
| `subdirector` | Consultar reportes agregados (sin datos clínicos de una persona). |
| `jefe_casa` | Ver incapacidades vigentes y hospitalizaciones de los estudiantes de su casa, **sin diagnóstico**. |
| `profesor` | Ver incapacidades vigentes de sus estudiantes, **sin diagnóstico**. |
| `estudiante` | Ver su propia historia, pedir y cancelar sus citas, y ver sus incapacidades. |
| Resto (`prefecto`, `bibliotecario`, `conserje`) | Sin acceso. |

Regla general: si un rol no está en la tabla, no ve nada médico. Toda vista privada usa `@login_required` y comprueba el grupo.

## 4. Requerimientos funcionales

| ID | Requerimiento | Prioridad |
|---|---|---|
| RF-ENF-01 | El sistema crea una historia médica por estudiante, con tipo de sangre, alergias, condiciones crónicas y observaciones. | Alta |
| RF-ENF-02 | El Enfermero puede consultar y editar la historia médica de cualquier estudiante. | Alta |
| RF-ENF-03 | El estudiante puede ver su propia historia médica, pero no editarla. | Media |
| RF-ENF-04 | El estudiante puede pedir una cita indicando motivo y fecha preferida. | Alta |
| RF-ENF-05 | El Enfermero puede confirmar, reprogramar, cancelar o marcar como atendida una cita. | Alta |
| RF-ENF-06 | La cita pasa por los estados: solicitada → confirmada → atendida, o cancelada. | Alta |
| RF-ENF-07 | El Enfermero puede registrar una atención con fecha, tipo (lesión, maldición, enfermedad, accidente de Quidditch, otro), síntomas, diagnóstico y tratamiento. | Alta |
| RF-ENF-08 | Una atención puede venir de una cita o registrarse directamente (urgencia). | Media |
| RF-ENF-09 | El Enfermero puede hospitalizar a un estudiante (cama, fecha de ingreso, motivo) y darle de alta. | Media |
| RF-ENF-10 | El sistema muestra la lista de estudiantes hospitalizados en este momento. | Media |
| RF-ENF-11 | El Enfermero puede administrar un catálogo de medicamentos y pociones con nombre, descripción, unidad y stock. | Media |
| RF-ENF-12 | Al registrar una atención se pueden entregar medicamentos; el stock se descuenta automáticamente. | Media |
| RF-ENF-13 | El sistema avisa cuando un medicamento queda por debajo de su stock mínimo. | Baja |
| RF-ENF-14 | El Enfermero puede emitir una incapacidad con fecha de inicio, fecha de fin y recomendaciones. | Alta |
| RF-ENF-15 | Profesores y jefes de casa ven las incapacidades vigentes de sus estudiantes sin el diagnóstico. | Alta |
| RF-ENF-16 | El Enfermero y el Director pueden ver reportes: atenciones por tipo, por casa y por periodo; hospitalizaciones; consumo de medicamentos. | Media |
| RF-ENF-17 | El sistema guarda quién consultó o modificó cada historia médica y cuándo. | Alta |
| RF-ENF-18 | El dashboard del Enfermero muestra citas del día, hospitalizados y alertas de stock. | Media |

## 5. Requerimientos no funcionales

| ID | Requerimiento |
|---|---|
| RNF-ENF-01 | **Privacidad**: ningún diagnóstico, síntoma o tratamiento aparece en vistas, listas o reportes de roles sin permiso. Se valida en el servidor, no solo ocultándolo en la plantilla. |
| RNF-ENF-02 | **Trazabilidad**: cada atención, hospitalización, entrega de medicamento e incapacidad guarda autor y fecha de creación y de última modificación. |
| RNF-ENF-03 | **Historial clínico inmutable**: una atención registrada no se borra; se corrige con una anotación nueva que queda en el historial. |
| RNF-ENF-04 | **Pruebas**: hay pruebas automáticas de permisos (cada rol ve solo lo suyo) y de las reglas de estado de citas, stock e incapacidades. |
| RNF-ENF-05 | **Migraciones**: el PR incluye las migraciones; los datos de ejemplo van en una migración o comando aparte, como `seed_users`. |
| RNF-ENF-06 | **Interfaz**: se usa el layout existente (`base.html`, AdminLTE 4) y el tema de casa del estudiante; textos en español; formularios accesibles con etiquetas. |
| RNF-ENF-07 | **Responsive**: las vistas funcionan en móvil. |

## 6. Modelo de datos propuesto

Propuesta inicial; se ajusta al implementar.

| Entidad | Campos principales | Relaciones |
|---|---|---|
| `HistoriaMedica` | tipo de sangre, alergias, condiciones crónicas, observaciones | 1 a 1 con `StudentProfile` |
| `Cita` | fecha y hora, motivo, estado (solicitada, confirmada, atendida, cancelada) | N a 1 con `StudentProfile`; N a 1 con el usuario Enfermero |
| `Atencion` | fecha, tipo, síntomas, diagnóstico, tratamiento, notas | N a 1 con `HistoriaMedica`; 0..1 a 1 con `Cita`; autor (usuario) |
| `Hospitalizacion` | cama, fecha de ingreso, motivo, fecha de alta, nota de alta | N a 1 con `HistoriaMedica`; 0..1 con `Atencion` |
| `Medicamento` | nombre, descripción, unidad, stock, stock mínimo | — |
| `EntregaMedicamento` | cantidad, fecha | N a 1 con `Atencion`; N a 1 con `Medicamento` |
| `Incapacidad` | fecha de inicio, fecha de fin, recomendaciones | N a 1 con `StudentProfile`; 0..1 con `Atencion`; autor |
| `AccesoHistoria` | usuario, fecha, acción (consulta o edición) | N a 1 con `HistoriaMedica` |

Todas las entidades clínicas llevan `creado_por`, `creado_en` y `actualizado_en`. Siguiendo `models/README.md`, cada modelo va en su propio archivo.

## 7. Dependencias e integración

| Módulo | Relación |
|---|---|
| 2. Estudiantes y profesores | Usa `StudentProfile` (casa del estudiante) y, cuando exista, la relación profesor–estudiante para RF-ENF-15. Queda abierto hasta que el módulo 2 entregue la relación profesor–estudiante (ver DEP-ENF-02 en `design.md`). |
| 7. Quidditch | Las lesiones en partidos se registran con el tipo "accidente de Quidditch". Quidditch puede consultar si un jugador tiene incapacidad vigente. |
| 10. Eventos y comunicaciones | Punto de integración futuro: enviar una lechuza al estudiante cuando se confirma su cita o se emite una incapacidad. |
| 12. Dashboard y reportes | Consume los totales de RF-ENF-16, nunca datos clínicos individuales. |

## 8. Preguntas abiertas

1. ¿Los jefes de casa deben ver el motivo general de una hospitalización (por ejemplo "lesión") o nada?
2. ¿El profesor ve las incapacidades de todos los estudiantes o solo de los suyos? Depende de que el módulo 2 tenga la relación profesor–estudiante.
3. ¿Hace falta un rol nuevo de "Sanador asistente" o basta con `enfermero`?
4. La hoja "Módulos" del Excel dice "sin asignar" en Enfermería y `Context/modulos.md` sugiere a `AleSalTovar` y `yexvez`. Según la hoja "Asignación", el principal es amigo jose y el colaborador es Jose. Conviene actualizar `modulos.md`.
5. Falta el usuario de GitHub de amigo jose para poder asignarle los PR.
