# Módulo: Admisiones

Documentación de producto del módulo **Admisiones** del Sistema Integral de Gestión de Hogwarts
(SIG-Hogwarts). Define **qué** debe hacer el módulo antes de escribir código.

- **Rama:** `feature/admisiones` → `devops`
- **Épica:** [`EP-11`](epicas.md)
- **Responsable principal:** `cccpxd` · **Colaboradores:** `Orteqk` (líder) y `Jhonwawe`
- **Estado:** especificación propuesta, implementación **no iniciada**

## Índice

| Documento | Qué contiene | Cuándo consultarlo |
|---|---|---|
| [`epicas.md`](epicas.md) | La épica EP-11 y sus tres bloques A/B/C | Para entender el alcance completo |
| [`historias.md`](historias.md) | 12 historias de usuario con criterios de aceptación | Para saber qué debe poder hacer cada actor |
| [`especificacion.md`](especificacion.md) | Reglas, RF, RNF, modelo de datos, estados, accesos, rutas y contratos | Para implementar y para escribir pruebas |
| [`issues.md`](issues.md) | 11 issues con checklist de tareas y Definition of Done | Para trabajar y abrir los PRs |
| [`tablero.md`](tablero.md) | Estado, dependencias, hitos y riesgos | Para seguimiento del avance |

## Alcance

**Dentro:** solicitud pública de ingreso, borrador y código de seguimiento, carga y verificación de
documentos, bandeja de revisión, decisiones (aprobar / rechazar / lista de espera), carta de
admisión, matrícula con asignación de año y casa, creación de la cuenta y el perfil del estudiante,
auditoría de todo el proceso y contrato de notificación.

**Fuera:** landing y páginas públicas del portal (módulo Portal), materias y calendario académico
(módulo Académico), mensajería por lechuzas (módulo Eventos y comunicaciones), pagos, datos médicos
(módulo Enfermería), reportes exportables (módulo Reportes), API REST y traducción de la interfaz.

## Cómo se derivó este documento

| Fuente | Qué aporta |
|---|---|
| `Context/modulos.md` §11 | Alcance, responsables, dependencia y criterios de cierre |
| `Context/especificacion.md` §14 | Aspirantes, carta automática y estados del proceso |
| `Context/especificacion.md` §3 y §7 | Admisiones pertenece al layout público, con botón en el hero |
| `Context/spec.md` §14 | Misma especificación en inglés |
| `Context/usuarios.md` | Roles existentes (no hay rol de aspirante) |
| `Howarts_app/Howarts_app/views.py` | `ROLE_DATA`: solo `director` lista "Admisiones" |
| `Howarts_app/Howarts_app/models/student.py` | `StudentProfile` solo tiene casa, no año académico |

## Decisiones registradas

| ID | Decisión |
|---|---|
| D-11-01 | El aspirante **no tiene cuenta**: formulario público + **código de seguimiento** de 12 caracteres, consultado junto con el correo del tutor |
| D-11-02 | Revisan y deciden **director y subdirector**; no se crea un rol nuevo ni se modifica el login |
| D-11-03 | La carta de admisión se genera en **HTML imprimible**, sin PDF ni dependencias nuevas |
| D-11-04 | Requisito de edad: **11 años cumplidos al 1 de septiembre** del año de ingreso |
| D-11-05 | El módulo usa **9 estados internos** que cubren los 4 del documento (Pendiente, Enviada, Aceptada, Rechazada) |
| D-11-06 | **Lista de espera** es un estado; los cupos por año quedan como decisión abierta `P-11-01` y no bloquean automáticamente |
| D-11-07 | La matrícula es **transaccional e idempotente**: crea cuenta y perfil una sola vez |
| D-11-08 | El **año académico** vive en la solicitud y en la matrícula; el módulo de estudiantes lo adopta después |
| D-11-09 | Documentos: **PDF, JPG o PNG, máximo 5 MB**, guardados fuera de `static/` y servidos solo con permiso |
| D-11-10 | **Consentimiento del tutor** obligatorio y minimización de datos de menores |
| D-11-11 | **No se borra nada**: una solicitud cambia de estado o se archiva; las decisiones son *append-only* |
| D-11-12 | Las notificaciones se emiten como **evento** para el módulo de lechuzas; Admisiones no envía correo propio |
| D-11-13 | La carta la firma el **director** configurado; si falta el nombre, se emite con el cargo y una advertencia |
| D-11-14 | Interfaz en español, modelos y variables en inglés; fechas en `America/Bogota` |
| D-11-15 | Ruta pública acordada: `/admisiones/`; el botón del landing lo añade el módulo Portal |

## Convenciones de identificadores

| Prefijo | Significado | Ejemplo |
|---|---|---|
| `EP-11` / `EP-11-A` | Épica / bloque de épica | `EP-11-B` = revisión y decisión |
| `HU-11-nn` | Historia de usuario | `HU-11-07` |
| `CA-nn.m` | Criterio de aceptación de la historia `nn` | `CA-07.2` |
| `RN-11-nn` | Regla de negocio | `RN-11-12` |
| `RF-11-nn` / `RNF-11-nn` | Requerimiento funcional / no funcional | `RF-11-09` |
| `I-11-nn` | Issue de implementación | `I-11-05` |
| `D-11-nn` / `P-11-nn` | Decisión tomada / decisión abierta | `D-11-07`, `P-11-01` |
| `S-11-nn` | Supuesto o riesgo | `S-11-03` |

## Glosario

- **Aspirante**: persona que solicita ingreso; menor de edad, representada por un tutor.
- **Solicitud**: registro de un aspirante para un año de ingreso concreto.
- **Código de seguimiento**: credencial aleatoria que permite consultar una solicitud sin cuenta.
- **Bandeja**: lista de solicitudes que el personal administrativo revisa.
- **Decisión**: cambio de estado con autor, fecha y motivo.
- **Carta de admisión**: documento emitido al aprobar, aceptado o rechazado por la familia.
- **Matrícula**: acto que asigna año y casa y crea la cuenta y el perfil del estudiante.
- **Cupo**: plaza disponible por año; hoy informativo, no bloqueante.

## Supuestos y riesgos

| ID | Supuesto o riesgo | Mitigación |
|---|---|---|
| S-11-01 | No existe rol `aspirante` ni cuenta pública | Código de seguimiento con sesión verificada (D-11-01) |
| S-11-02 | `StudentProfile` no tiene año académico | El año se guarda en la solicitud y la matrícula; contrato con estudiantes (`especificacion.md` §10) |
| S-11-03 | `settings.py` no define `MEDIA_ROOT`/`MEDIA_URL` | Se añaden en `I-11-05`, avisando al equipo porque afecta a todo el proyecto |
| S-11-04 | El repositorio no tiene CI ni pruebas y `db.sqlite3` está versionada | Pruebas por issue; no commitear la base |
| S-11-05 | Solo `director` tiene "Admisiones" en `ROLE_DATA` | Añadir la entrada para `subdirector` en `I-11-06` |
| S-11-06 | No hay tablas de admisiones (última migración: `0003`) | La primera migración del módulo es la `0004` |
| S-11-07 | `settings.py` define `TIME_ZONE = 'UTC'` | Mostrar las fechas en `America/Bogota` dentro del módulo; cambiar la zona global se decide con DevOps |

## Mantenimiento

- Un cambio de regla se hace **primero** aquí, con su `RN`/`RF`, y luego baja a los issues.
- Los IDs no se renumeran; un requisito retirado se marca como *descartado*.
- Cada PR cita el issue `I-11-nn` y las historias `HU-11-nn` que resuelve.
