# Issues y tareas — Admisiones

Backlog de implementación del módulo. Cada issue cabe en un PR hacia `devops`. El estado vive en
[`tablero.md`](tablero.md); aquí está el detalle.

**Convención de PR:** `[admisiones] descripción breve`, con el issue y las historias que resuelve en
la descripción.

## Resumen

| ID | Issue | Épica | Tamaño | Depende de | Historias |
|---|---|---|---|---|---|
| I-11-01 | Aprobar especificación y backlog | — | S | — | todas |
| I-11-02 | Modelo de datos, migración y admin | A | M | I-11-01 | 01, 03, 04, 05, 09, 10, 11 |
| I-11-03 | Acceso público y de gestión | A | S | I-11-02 | 01, 02, 04 |
| I-11-04 | Formulario público, borrador y seguimiento | A | M | I-11-03 | 01, 02, 04 |
| I-11-05 | Documentos y almacenamiento | A | M | I-11-03 | 03 |
| I-11-06 | Bandeja de revisión | B | M | I-11-07 | 06 |
| I-11-07 | Estados y validaciones | B | M | I-11-03 | 01, 07, 08 |
| I-11-08 | Carta de admisión | C | S | I-11-07 | 05 |
| I-11-09 | Matrícula, cuenta y perfil | C | M | I-11-07 | 09, 10 |
| I-11-10 | Auditoría del proceso | B | S | I-11-07 | 11 |
| I-11-11 | Contrato de notificación y pruebas E2E | C | S | I-11-09 | 12 |

Tamaños: **S** ≈ 1–2 días, **M** ≈ 3–5 días de una persona.

## Definition of Done (común a los issues de código)

1. Cumple sus criterios de aceptación y las reglas `RN` que le aplican.
2. Tiene pruebas automatizadas que pasan con `python manage.py test`.
3. Incluye migración reproducible y reversible si toca modelos.
4. Respeta la matriz de acceso de `especificacion.md` §7.
5. No añade dependencias nuevas ni modifica `login_view`.
6. Actualiza la documentación de este paquete si cambia un comportamiento.
7. Se probó a mano el flujo público sin sesión y el flujo de gestión con sesión.
8. El PR cita issue, historias y reglas, e incluye captura si cambió una pantalla.

---

## I-11-01 · Aprobar especificación y backlog del módulo

| | |
|---|---|
| **Tipo** | Documentación |
| **Tamaño** | S |
| **Depende de** | — |

**Objetivo:** dejar por escrito alcance, reglas, modelo, accesos, historias e issues antes de
escribir código.

**Tareas**

- [x] Redactar `README.md`, `epicas.md`, `historias.md`, `especificacion.md`, `issues.md` y `tablero.md`.
- [x] Enlazar la carpeta desde `Context/modulos.md` §11.
- [ ] Revisión de `cccpxd` (principal), `Orteqk` y `Jhonwawe` (colaboradores).
- [ ] Cerrar `P-11-01` … `P-11-06` de `especificacion.md` §13.
- [ ] Validar la lectura de los cuatro estados del documento (`P-11-02`).
- [ ] Abrir el PR a `devops` con el checklist de `Context/modulos.md`.

**Criterio de aceptación:** el PR se aprueba sin cambios de alcance pendientes y el tablero queda
listo para asignar.

---

## I-11-02 · Modelo de datos, migración y admin

| | |
|---|---|
| **Tipo** | Tarea técnica |
| **Tamaño** | M |
| **Depende de** | I-11-01 |
| **Historias** | HU-11-01, HU-11-03, HU-11-04, HU-11-05, HU-11-09, HU-11-10, HU-11-11 |
| **Requerimientos** | RF-11-01 … RF-11-10; RNF-11-02, RNF-11-10, RNF-11-11 |

**Objetivo:** crear `Applicant`, `Application`, `ApplicationDocument`, `ApplicationDecision`,
`AdmissionLetter` y `Enrolment` con sus invariantes, su migración y su registro en el panel de
administración en modo lectura para el histórico.

**Tareas**

- [ ] Modelo `Applicant` con documento único por tipo, datos del aspirante y del tutor.
- [ ] Modelo `Application` con año, estado, código de seguimiento único y fechas.
- [ ] Restricción única `(applicant, academic_year)` (RN-11-02).
- [ ] Modelo `ApplicationDocument` con tipo, archivo, estado y cadena de reemplazos.
- [ ] Modelo `ApplicationDecision` sin permisos de edición ni borrado (RN-11-21).
- [ ] Modelo `AdmissionLetter` con número único y fechas de emisión/aceptación/rechazo.
- [ ] Modelo `Enrolment` uno a uno con la solicitud, año, casa y usuario.
- [ ] Índices por `(academic_year, state)` y por `tracking_code`.
- [ ] Migración `0004` reversible que no toca tablas existentes.
- [ ] Admin: histórico y decisiones en solo lectura; documentos sin descarga pública.
- [ ] Pruebas: invariantes, unicidad, migración hacia adelante y atrás.

**Criterio de aceptación:** `migrate` y su reversión funcionan, y los datos inválidos fallan en la
capa de modelo, no solo en el formulario.

---

## I-11-03 · Acceso público y de gestión

| | |
|---|---|
| **Tipo** | Tarea técnica |
| **Tamaño** | S |
| **Depende de** | I-11-02 |
| **Historias** | HU-11-01, HU-11-02, HU-11-04 |
| **Requerimientos** | RF-11-13; RNF-11-01, RNF-11-07 |

**Objetivo:** un único punto de verdad para "quién entra a qué", separando el flujo público del de
gestión sin crear usuarios para los aspirantes.

**Tareas**

- [ ] Comprobación de rol para gestión reutilizando los grupos existentes (`director`,
      `subdirector`); 403 para el resto.
- [ ] Sesión de seguimiento: verificación por código + correo, guardada en sesión y caducable.
- [ ] Regla de que el código **no** viaja en la URL (RN-11-12).
- [ ] Límite de intentos de verificación (RN-11-13).
- [ ] Utilidades de acceso a la solicitud propia frente a cualquier solicitud.
- [ ] Pruebas: sin sesión, sesión verificada, sesión de otro rol, intento de enumeración.

**Criterio de aceptación:** ninguna vista de gestión responde sin rol autorizado y ninguna vista
pública permite ver solicitudes ajenas.

---

## I-11-04 · Formulario público, borrador y seguimiento

| | |
|---|---|
| **Tipo** | Historia |
| **Tamaño** | M |
| **Depende de** | I-11-03 |
| **Historias** | HU-11-01, HU-11-02, HU-11-04 |
| **Requerimientos** | RF-11-01, RF-11-02, RF-11-04, RF-11-12 |

**Objetivo:** que una familia complete la solicitud y consulte su estado sin cuenta, con un código
de seguimiento seguro.

**Tareas**

- [ ] Formulario público con datos del aspirante, del tutor y consentimiento.
- [ ] Guardado de borrador y reanudación por código + correo.
- [ ] Generación de código de 12 caracteres, único y no secuencial, mostrado una vez.
- [ ] Pantalla de seguimiento con estado, fecha y documentación pendiente.
- [ ] Mensajes genéricos ante código o correo incorrectos.
- [ ] Validación de edad y duplicados en el envío.
- [ ] Plantilla con el layout público existente y adaptación a móvil.
- [ ] Fechas del seguimiento en `America/Bogota` sin cambiar `TIME_ZONE` global (S-11-07).
- [ ] Pruebas: alta, borrador, reanudación, envío, seguimiento, errores y límite de intentos.

**Criterio de aceptación:** una persona sin cuenta completa el flujo de punta a punta en móvil y no
puede ver datos de otra solicitud.

---

## I-11-05 · Documentos y almacenamiento

| | |
|---|---|
| **Tipo** | Historia / infraestructura |
| **Tamaño** | M |
| **Depende de** | I-11-03 |
| **Historias** | HU-11-03 |
| **Requerimientos** | RF-11-03; RNF-11-06 |
| **Reglas** | RN-11-07 … RN-11-10 |

**Objetivo:** subir, verificar y reemplazar documentos con validación de tipo y tamaño, y servirlos
solo con permiso.

**Tareas**

- [ ] Configurar `MEDIA_ROOT` y `MEDIA_URL` en `settings.py` (aviso al equipo, S-11-03).
- [ ] Ruta de almacenamiento por año y solicitud, fuera de `static/`.
- [ ] Validación de extensión, MIME y tamaño máximo de 5 MB en servidor.
- [ ] Saneado del nombre original y almacenamiento del nombre como dato.
- [ ] Vista de descarga con permiso (personal o tutor verificado).
- [ ] Estados de documento y motivo de rechazo.
- [ ] Reemplazo con historial (`replaced_by`) sin perder el anterior.
- [ ] Pruebas: tipos permitidos, rechazos, tamaño, descarga sin permiso y reemplazo.

**Criterio de aceptación:** no se puede subir un ejecutable ni descargar un documento sin permiso, y
el reemplazo conserva el historial.

---

## I-11-06 · Bandeja de revisión

| | |
|---|---|
| **Tipo** | Historia |
| **Tamaño** | M |
| **Depende de** | I-11-07 |
| **Historias** | HU-11-06 |
| **Requerimientos** | RF-11-05 |

**Objetivo:** que la dirección vea y priorice todas las solicitudes desde un solo lugar.

**Tareas**

- [ ] Listado con estado, año, edad calculada y situación documental.
- [ ] Filtros por estado, año y documento; orden por antigüedad y paginación.
- [ ] Conteos por estado y cupos informativos del año.
- [ ] Entrada "Admisiones" en `ROLE_DATA` para `subdirector` (S-11-05).
- [ ] Enlace desde el dashboard y el menú lateral.
- [ ] Pruebas: filtros, paginación, 403 para otros roles y conteos correctos.

**Criterio de aceptación:** la bandeja muestra todas las solicitudes del año con datos suficientes
para decidir sin abrir cada una.

---

## I-11-07 · Estados y validaciones

| | |
|---|---|
| **Tipo** | Tarea técnica / historia |
| **Tamaño** | M |
| **Depende de** | I-11-03 |
| **Historias** | HU-11-01, HU-11-07, HU-11-08 |
| **Requerimientos** | RF-11-02, RF-11-06, RF-11-12, RF-11-14 |
| **Reglas** | RN-11-01 … RN-11-07, RN-11-14 … RN-11-16, RN-11-24 |

**Objetivo:** concentrar en un servicio las transiciones y validaciones para que no exista otra vía
de cambiar el estado.

**Tareas**

- [ ] Servicio de transición con tabla de transiciones permitidas (RN-11-05).
- [ ] Validaciones: edad, duplicado, documentos obligatorios, consentimiento.
- [ ] Decisión con motivo obligatorio en rechazo y lista de espera.
- [ ] Registro `ApplicationDecision` en cada transición.
- [ ] Rechazo de transiciones inválidas con mensaje de negocio.
- [ ] Pantalla de decisión con resumen de requisitos y confirmación.
- [ ] Pruebas: cada transición válida, cada una inválida, edad límite y duplicados.

**Criterio de aceptación:** ningún estado cambia sin pasar por el servicio y sin dejar una decisión
registrada.

---

## I-11-08 · Carta de admisión

| | |
|---|---|
| **Tipo** | Historia |
| **Tamaño** | S |
| **Depende de** | I-11-07 |
| **Historias** | HU-11-05 |
| **Requerimientos** | RF-11-07, RF-11-08 |
| **Reglas** | RN-11-14 … RN-11-16 |

**Objetivo:** emitir una carta formal, numerada e imprimible, y registrar la respuesta de la familia.

**Tareas**

- [ ] Numeración `ADM-<año>-<secuencial>` sin huecos ni repeticiones.
- [ ] Plantilla imprimible con datos del aspirante, año, fecha y firma del director (D-11-13).
- [ ] Emisión automática al pasar a `aceptada`.
- [ ] Acciones de aceptar y rechazar desde el seguimiento, con fecha y motivo.
- [ ] Comportamiento si falta el nombre del director configurado.
- [ ] Pruebas: número único, emisión solo en aceptada, doble respuesta y regeneración.

**Criterio de aceptación:** la carta se imprime correctamente en A4 y una solicitud no puede tener
dos respuestas.

---

## I-11-09 · Matrícula, cuenta y perfil

| | |
|---|---|
| **Tipo** | Historia / integración |
| **Tamaño** | M |
| **Depende de** | I-11-07 |
| **Historias** | HU-11-09, HU-11-10 |
| **Requerimientos** | RF-11-09 |
| **Reglas** | RN-11-17 … RN-11-19 |

**Objetivo:** convertir una solicitud aceptada en un estudiante con año, casa, cuenta y perfil, sin
duplicados.

**Tareas**

- [ ] Pantalla de matrícula con año (1..7) y casa, y confirmación.
- [ ] Transacción única: matrícula + usuario + `StudentProfile` + grupo `estudiante`.
- [ ] Política de nombre de usuario y contraseña temporal, sin tocar `login_view`.
- [ ] Vinculación si el correo ya existe en lugar de duplicar.
- [ ] Idempotencia por solicitud (RN-11-17).
- [ ] Contraseña temporal mostrada una vez al personal y delegada a notificación.
- [ ] Pruebas: matrícula feliz, repetición, correo existente, fallo a mitad y casa correcta.

**Criterio de aceptación:** tras matricular, el estudiante inicia sesión y ve su casa; repetir la
operación no crea nada nuevo.

---

## I-11-10 · Auditoría del proceso

| | |
|---|---|
| **Tipo** | Historia |
| **Tamaño** | S |
| **Depende de** | I-11-07 |
| **Historias** | HU-11-11 |
| **Requerimientos** | RF-11-10 |
| **Reglas** | RN-11-21 |

**Objetivo:** ofrecer el histórico completo de cada solicitud, sin posibilidad de alterarlo.

**Tareas**

- [ ] Línea de tiempo en la ficha con decisiones y validaciones de documentos.
- [ ] Sin acciones de edición ni borrado en la interfaz ni en el admin.
- [ ] Registro del autor y la fecha en cada verificación de documento.
- [ ] Pruebas: histórico completo, inmutabilidad y solicitud antigua.

**Criterio de aceptación:** la ficha cuenta toda la vida de la solicitud y ningún usuario puede
alterar ese relato.

---

## I-11-11 · Contrato de notificación y pruebas E2E

| | |
|---|---|
| **Tipo** | Integración / cierre |
| **Tamaño** | S |
| **Depende de** | I-11-09 |
| **Historias** | HU-11-12 |
| **Requerimientos** | RF-11-11 |
| **Reglas** | RN-11-23 |

**Objetivo:** dejar acordado el evento hacia lechuzas y probar el flujo completo de admisión a
matrícula.

**Tareas**

- [ ] Acordar con el equipo de lechuzas el nombre y la carga del evento (`especificacion.md` §10.2).
- [ ] Emisión del evento en cada decisión, con reintento idempotente.
- [ ] Comportamiento cuando el módulo de lechuzas no está disponible.
- [ ] Prueba end-to-end: solicitud → documentos → revisión → carta → matrícula → inicio de sesión.
- [ ] Datos de ejemplo solo para desarrollo.
- [ ] Revisión final de la documentación del paquete.

**Criterio de aceptación:** el flujo completo pasa de punta a punta y un fallo de notificación no
pierde la decisión.

---

## Orden sugerido de ejecución

```text
I-11-01 ─► I-11-02 ─► I-11-03 ─┬─► I-11-04 ─► I-11-05
                               └─► I-11-07 ─┬─► I-11-06
                                            ├─► I-11-08
                                            ├─► I-11-09 ─► I-11-11
                                            └─► I-11-10
```

Detalle: I-11-04 y I-11-05 pueden avanzar en paralelo con I-11-06 una vez cerrado I-11-03. I-11-07
es el cuello de botella del módulo: sin él no hay bandeja, carta, matrícula ni auditoría.
