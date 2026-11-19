# Especificación funcional — Admisiones

**Épica:** EP-11 · **Rama:** `feature/admisiones` · **Versión:** 1.0

Fuente única de verdad del módulo. Cada regla tiene un identificador estable (`RN`), cada
requerimiento uno propio (`RF`/`RNF`) y cada escenario sirve como criterio de prueba. No contiene
código: describe comportamiento.

---

## 1. Actores y acceso

| Actor | Cómo accede | Qué puede hacer |
|---|---|---|
| Aspirante / tutor | Público, sin cuenta | Crear y guardar la solicitud, subir documentos, consultar el estado con código + correo, ver la carta |
| Director | Sesión, grupo `director` | Todo: bandeja, revisión, decisiones, carta, matrícula, auditoría |
| Subdirector | Sesión, grupo `subdirector` | Igual que el director |
| Resto de roles | Sesión | Sin acceso al módulo (403) |

> El aspirante **no es un usuario de Django** (D-11-01). No se crea un grupo nuevo ni se modifica
> `login_view`. La cuenta del estudiante nace en la matrícula, reutilizando el sistema de usuarios
> existente.

---

## 2. Reglas de negocio

### 2.1 Requisitos del aspirante

- **RN-11-01** El aspirante debe tener **11 años cumplidos al 1 de septiembre** del año de ingreso.
  Si no los cumple, la solicitud no se puede enviar.
- **RN-11-02** Solo puede existir **una solicitud por aspirante y año de ingreso**. El aspirante se
  identifica por `tipo + número de documento`.
- **RN-11-03** El año de ingreso se escribe como `AAAA-AAAA` y solo se admiten valores razonables
  (el año actual o el siguiente; el resto requiere decisión de dirección).
- **RN-11-04** El **consentimiento del tutor** es obligatorio para enviar y para matricular
  (D-11-10, RN-11-17).

### 2.2 Estados

- **RN-11-05** Una solicitud solo recorre estas transiciones; cualquier otra se rechaza:

  | Desde | Hacia | Quién | Condición |
  |---|---|---|---|
  | `borrador` | `enviada` | aspirante | Datos completos, consentimiento y documentos obligatorios (`RN-11-07`) |
  | `enviada` | `en_revision` | director/subdirector | Toma de la solicitud |
  | `en_revision` | `aceptada` | director/subdirector | Decisión con motivo opcional |
  | `en_revision` | `rechazada` | director/subdirector | Motivo obligatorio |
  | `en_revision` | `lista_espera` | director/subdirector | Motivo obligatorio |
  | `lista_espera` | `aceptada` | director/subdirector | Liberación de cupo |
  | `lista_espera` | `rechazada` | director/subdirector | Fin del proceso |
  | `aceptada` | `matriculada` | director/subdirector | Carta aceptada por la familia (`RN-11-11`) |
  | `aceptada` | `no_matriculada` | aspirante (rechazo de carta) o dirección | Carta rechazada o familia no se presenta |
  | `borrador` | `abandonada` | sistema | 90 días sin cambios (`RN-11-16`) |

- **RN-11-06** Una solicitud **no se borra**: cambia de estado o se archiva (D-11-11). Las
  decisiones son *append-only*.
- **RN-11-07** Para enviar hacen falta **cuatro documentos**: identidad del aspirante, partida o
  acta de nacimiento, fotografía reciente y consentimiento firmado del tutor.
- **RN-11-08** Cada documento tiene estado propio (`pendiente`, `validado`, `rechazado`) y, si se
  rechaza, un motivo. Reemplazar un documento conserva el anterior como histórico.

### 2.3 Archivos

- **RN-11-09** Se aceptan **PDF, JPG y PNG de hasta 5 MB**. Se rechazan ejecutables, archivos sin
  extensión permitida y nombres con rutas. El nombre original se guarda como dato, no como ruta.
- **RN-11-10** Los documentos **no** se guardan bajo `static/` ni se sirven por URL pública: se
  descargan mediante una vista que comprueba permiso.

### 2.4 Seguimiento

- **RN-11-11** El **código de seguimiento** tiene 12 caracteres alfanuméricos aleatorios, es único y
  no secuencial. Se muestra una sola vez al enviar.
- **RN-11-12** Para consultar se exige **código + correo del tutor**. El código nunca viaja en la
  URL; se envía por `POST` y la verificación vive en la sesión.
- **RN-11-13** Ante un código inexistente o un correo que no coincide, la respuesta es **genérica**
  y no revela si la solicitud existe (evita enumeración).

### 2.5 Carta de admisión

- **RN-11-14** La carta solo se emite para solicitudes `aceptada`. Tiene **número único** con
  formato `ADM-<año>-<secuencial>`, fecha de emisión y firma del director (D-11-13).
- **RN-11-15** Regenerar la carta **no cambia el número**: se conserva el original.
- **RN-11-16** La familia puede **aceptar o rechazar** la carta. Sin carta aceptada no hay
  matrícula.

### 2.6 Matrícula

- **RN-11-17** La matrícula asigna **año (1 a 7)** y **casa** (una de las cuatro claves), registra
  autor y fecha, y es **idempotente**: repetirla no crea una segunda matrícula.
- **RN-11-18** La matrícula crea la **cuenta y el perfil** del estudiante en una sola transacción.
  Si ya existe un usuario con ese correo, se vincula en lugar de duplicarlo.
- **RN-11-19** Un aspirante `rechazado` no puede matricularse. Un año de ingreso cerrado tampoco
  admite matrículas nuevas (lo decide dirección).

### 2.7 Privacidad y trazabilidad

- **RN-11-20** Los datos de menores se minimizan: solo lo necesario para la admisión, sin datos
  médicos ni económicos. No se registran en URL, en logs ni en mensajes de error.
- **RN-11-21** Toda decisión guarda **estado anterior, estado nuevo, autor, fecha y motivo**, y no
  se puede editar ni borrar.
- **RN-11-22** Fechas mostradas en `America/Bogota`. Los borradores se marcan `abandonada` a los
  **90 días** sin cambios; no se eliminan.
- **RN-11-23** Las notificaciones se emiten como **evento**; si el módulo de lechuzas falla, la
  decisión **no** se revierte y la notificación queda pendiente.
- **RN-11-24** El **motivo** es obligatorio al rechazar y al enviar a lista de espera; al aprobar es
  opcional. El motivo visible para la familia no incluye notas internas.

---

## 3. Requerimientos funcionales

### RF-11-01 · Crear y guardar un borrador

```text
Cuando una persona abre /admisiones/ sin sesión
Entonces ve el formulario de solicitud con los campos y el consentimiento del tutor
Cuando guarda sin enviar
Entonces la solicitud queda en estado "borrador" con un código de seguimiento
Y puede retomarla más tarde con código + correo del tutor
```

### RF-11-02 · Enviar la solicitud

```text
Cuando el tutor intenta enviar con todos los datos, el consentimiento y los cuatro documentos
Entonces la solicitud pasa a "enviada", se registra la fecha y se muestra el código
Cuando falta un documento, el consentimiento o un campo obligatorio
Entonces el envío se rechaza indicando exactamente qué falta
```

### RF-11-03 · Gestionar documentos

```text
Cuando el tutor sube un PDF de 2 MB como documento de identidad
Entonces el archivo se guarda y queda en estado "pendiente" de verificación
Cuando sube un .exe o un archivo de 6 MB
Entonces el sistema lo rechaza con un mensaje claro
```

### RF-11-04 · Consultar el estado

```text
Cuando el tutor envía el código y su correo
Entonces ve el estado actual, la fecha del último cambio y qué documentación falta
Cuando el código o el correo no coinciden
Entonces recibe un mensaje genérico, sin pistas sobre la solicitud
```

### RF-11-05 · Bandeja de revisión

```text
Cuando la dirección abre la bandeja
Entonces ve las solicitudes con estado, año de ingreso, edad y situación documental
Y puede filtrar por estado, año y documento
Y puede ordenar por antigüedad
```

### RF-11-06 · Decidir

```text
Cuando la dirección aprueba una solicitud en revisión
Entonces el estado pasa a "aceptada" y queda registrada la decisión con autor y fecha
Cuando rechaza o envía a lista de espera sin motivo
Entonces el sistema lo rechaza: el motivo es obligatorio
Cuando intenta decidir sobre una solicitud en borrador o ya matriculada
Entonces el sistema lo rechaza
```

### RF-11-07 · Emitir la carta de admisión

```text
Cuando una solicitud pasa a "aceptada"
Entonces se emite una carta numerada con nombre del aspirante, año de ingreso y firma del director
Y la familia puede verla e imprimirla desde el seguimiento
Cuando se intenta emitir para una solicitud no aceptada
Entonces el sistema lo rechaza
```

### RF-11-08 · Aceptar o rechazar la carta

```text
Cuando la familia acepta la carta desde el seguimiento
Entonces se registra la fecha de aceptación y la solicitud queda lista para matrícula
Cuando la rechaza
Entonces la solicitud pasa a "no_matriculada" y se conserva el motivo
```

### RF-11-09 · Matricular

```text
Cuando la dirección matricula una solicitud aceptada con carta aceptada, año y casa
Entonces se crea la matrícula, la cuenta y el perfil del estudiante en una transacción
Y la solicitud queda "matriculada"
Cuando se repite la misma matrícula
Entonces el sistema devuelve la existente sin duplicar cuenta, perfil ni matrícula
```

### RF-11-10 · Auditar el histórico

```text
Cuando la dirección abre la ficha de una solicitud
Entonces ve todas las decisiones con estado anterior, estado nuevo, autor, fecha y motivo
Y no existe ninguna acción para editar ni borrar ese histórico
```

### RF-11-11 · Notificar la decisión

```text
Cuando se registra una decisión
Entonces se emite un evento con los datos mínimos para el módulo de lechuzas
Cuando la notificación falla
Entonces la decisión sigue vigente y la notificación queda pendiente
```

### RF-11-12 · Validar edad y duplicados

```text
Cuando el aspirante cumple 11 años después del 1 de septiembre del año de ingreso
Entonces el sistema indica que aún no cumple la edad y no permite enviar
Cuando ya existe una solicitud del mismo documento para ese año
Entonces el sistema lo indica y no crea otra
```

### RF-11-13 · Proteger los datos del aspirante

```text
Cuando alguien intenta abrir un documento por URL directa sin permiso
Entonces el sistema responde 403
Cuando se muestran errores de seguimiento
Entonces no aparecen nombres, correos ni estados de otras solicitudes
```

### RF-11-14 · Aplicar solo transiciones válidas

```text
Cuando se intenta pasar de "rechazada" a "matriculada"
Entonces el sistema lo rechaza con un error de negocio
Cuando se intenta una transición no listada en RN-11-05
Entonces no cambia el estado y no se registra una decisión nueva
```

---

## 4. Requerimientos no funcionales

| ID | Requerimiento | Criterio verificable |
|---|---|---|
| RNF-11-01 | Autorización en servidor | Cada vista pública y cada vista de gestión valida acceso; probado con sesión y sin sesión |
| RNF-11-02 | Transaccionalidad | Envío, decisión y matrícula corren en transacción; un fallo no deja estados intermedios |
| RNF-11-03 | Idempotencia | Repetir la matrícula o el envío no duplica registros |
| RNF-11-04 | Rendimiento | La bandeja pagina en una consulta; por debajo de 300 ms con 5 000 solicitudes |
| RNF-11-05 | Sin dependencias nuevas | Carta en HTML/CSS imprimible; nada de generación de PDF |
| RNF-11-06 | Seguridad de archivos | Tipo y tamaño validados en servidor, nombre saneado, descarga con permiso, sin ejecución |
| RNF-11-07 | Privacidad de menores | Consentimiento, minimización, sin datos personales en URL ni logs |
| RNF-11-08 | Accesibilidad | Formulario público con etiquetas, errores asociados al campo y navegación por teclado |
| RNF-11-09 | Idioma y fechas | Interfaz en español, código en inglés, fechas en `America/Bogota` |
| RNF-11-10 | Reversibilidad | La migración del módulo tiene operación inversa |
| RNF-11-11 | Pruebas automatizadas | Cada transición de estado y cada validación tiene prueba |
| RNF-11-12 | Compatibilidad | Login, dashboard y páginas de casas siguen funcionando si el módulo se despliega solo |

> **Nota RNF-11-06:** guardar archivos exige `MEDIA_ROOT`/`MEDIA_URL`, que hoy no existen en
> `settings.py`. Se añaden en `I-11-05`; es un cambio que afecta a todo el proyecto y debe avisarse
> al equipo (S-11-03).

---

## 5. Modelo de datos (contrato)

### 5.1 `Applicant` — Aspirante

| Campo | Tipo | Reglas |
|---|---|---|
| `document_type` | enumerado | `TI`, `CC`, `pasaporte`, `otro` |
| `document_number` | texto | Único junto con `document_type` |
| `first_name`, `last_name` | texto | Obligatorios, 2..80 caracteres |
| `birth_date` | fecha | Obligatoria; base de `RN-11-01` |
| `guardian_name` | texto | Obligatorio |
| `guardian_email` | correo | Obligatorio y único por solicitud; se usa en el seguimiento |
| `guardian_phone` | texto | Opcional |
| `address`, `city` | texto | Opcionales |
| `magical_background` | booleano | Indica si proviene de familia mágica |
| `background_notes` | texto | Opcional, ≤ 500 |
| `previous_school` | texto | Opcional |
| `created_at`, `updated_at` | fecha y hora | Automáticos |

### 5.2 `Application` — Solicitud

| Campo | Tipo | Reglas |
|---|---|---|
| `applicant` | referencia a `Applicant` | Obligatoria |
| `academic_year` | texto | Formato `AAAA-AAAA` (`RN-11-03`) |
| `grade_requested` | entero | 1..7 |
| `state` | enumerado | Los estados de `RN-11-05` |
| `tracking_code` | texto, único | 12 caracteres (`RN-11-11`) |
| `consent_accepted_at` | fecha y hora, nulo | Obligatorio para enviar |
| `submitted_at` | fecha y hora, nulo | Al pasar a `enviada` |
| `last_state_change_at` | fecha y hora | Automático |
| `internal_notes` | texto, opcional | Solo personal |

**Invariantes:** único `(applicant, academic_year)`; `tracking_code` único; sin operaciones de
borrado; `submitted_at` obligatorio si el estado no es `borrador`/`abandonada`.

### 5.3 `ApplicationDocument`

| Campo | Tipo | Reglas |
|---|---|---|
| `application` | referencia | Obligatoria |
| `kind` | enumerado | `identidad`, `nacimiento`, `foto`, `consentimiento`, `otro` |
| `file` | archivo | PDF/JPG/PNG ≤ 5 MB (`RN-11-09`) |
| `original_name` | texto | Nombre saneado, sin rutas |
| `size`, `mime` | entero, texto | Se guardan al subir |
| `status` | enumerado | `pendiente`, `validado`, `rechazado` |
| `reviewed_by`, `reviewed_at`, `reject_reason` | varios | Obligatorios si `rechazado` |
| `replaced_by` | referencia propia, nula | Historial de reemplazos |

### 5.4 `ApplicationDecision` — Decisión (append-only)

| Campo | Tipo | Reglas |
|---|---|---|
| `application` | referencia | Obligatoria |
| `from_state`, `to_state` | enumerado | Deben ser una transición válida |
| `decided_by` | usuario | Obligatorio |
| `reason` | texto | Obligatorio en rechazo y lista de espera; opcional en aprobación |
| `created_at` | fecha y hora | Automática |

Sin actualizaciones ni borrados (`RN-11-21`).

### 5.5 `AdmissionLetter`

| Campo | Tipo | Reglas |
|---|---|---|
| `application` | referencia uno a uno | Una carta por solicitud |
| `number` | texto, único | `ADM-<año>-<secuencial>` |
| `issued_at`, `issued_by` | fecha, usuario | Automáticos |
| `accepted_at`, `declined_at` | fecha y hora, nulas | Excluyentes entre sí |

### 5.6 `Enrolment` — Matrícula

| Campo | Tipo | Reglas |
|---|---|---|
| `application` | referencia uno a uno | Una matrícula por solicitud (`RN-11-17`) |
| `academic_year` | texto | Igual al de la solicitud |
| `grade` | entero | 1..7 |
| `house` | clave de casa | `gryffindor`, `hufflepuff`, `ravenclaw`, `slytherin` |
| `student_user` | usuario | Creado o vinculado al matricular |
| `enrolled_at`, `enrolled_by` | fecha, usuario | Automáticos |

### 5.7 Relaciones con lo existente

- `Enrolment.student_user` apunta al usuario de Django existente y crea su `StudentProfile` con la
  casa.
- No se tocan las tablas de `auth` más allá de crear el usuario y asignarle el grupo `estudiante`.
- `academic_year` y `grade` quedan en `Enrolment` hasta que el módulo de estudiantes amplíe
  `StudentProfile` (§10).

---

## 6. Estados y correspondencia con el documento

| Estado interno | Significado | Equivalente en `especificacion.md` §14 |
|---|---|---|
| `borrador` | Incompleta, aún no enviada | — (no existe en el documento) |
| `enviada` | Recibida, sin revisar | **Pendiente** |
| `en_revision` | La dirección la está revisando | **Pendiente** |
| `lista_espera` | Apta, sin cupo | — (ampliación) |
| `aceptada` | Aprobada, carta emitida | **Enviada** (carta enviada) |
| `matriculada` | La familia aceptó y se matriculó | **Aceptada** |
| `rechazada` | Rechazada por el colegio o por la familia | **Rechazada** |
| `no_matriculada` | Aceptada pero no se presentó | **Rechazada** |
| `abandonada` | Borrador sin actividad 90 días | — (técnico) |

**Nota:** el documento original define solo cuatro estados y no distingue "carta enviada" de
"familia aceptó". Esta lectura se registra como `P-11-02` para que la confirmen.

---

## 7. Matriz de acceso

| Acción | Público (código) | `director` | `subdirector` | Otros roles |
|---|---|---|---|---|
| Crear solicitud y borrador | ✅ | ✅ | ✅ | ❌ |
| Subir documentos de su solicitud | ✅ | ✅ | ✅ | ❌ |
| Consultar su solicitud | ✅ (código + correo) | ✅ | ✅ | ❌ |
| Ver e imprimir su carta | ✅ (código + correo) | ✅ | ✅ | ❌ |
| Aceptar o rechazar su carta | ✅ (código + correo) | ✅ | ✅ | ❌ |
| Bandeja y ficha de cualquier solicitud | ❌ | ✅ | ✅ | ❌ |
| Ver y validar documentos | ❌ | ✅ | ✅ | ❌ |
| Decidir | ❌ | ✅ | ✅ | ❌ |
| Emitir carta | ❌ | ✅ | ✅ | ❌ |
| Matricular | ❌ | ✅ | ✅ | ❌ |
| Consultar auditoría | ❌ | ✅ | ✅ | ❌ |

**Notas**

- "Público" siempre exige código + correo del tutor; nunca una URL con el código dentro.
- Un usuario con sesión de otro rol que abra `/admisiones/gestion/` recibe 403, no un redirect.
- El aspirante no ve notas internas, ni el revisor, ni valoraciones.

---

## 8. Flujos

### 8.1 Solicitud

1. El tutor entra a `/admisiones/` y completa los datos del aspirante y del tutor.
2. Guarda el borrador; recibe un código de seguimiento (se muestra una vez).
3. Sube los cuatro documentos; cada uno queda `pendiente`.
4. Al enviar, el servidor valida edad, duplicado, consentimiento y documentos.
5. La solicitud pasa a `enviada`; el tutor queda en la pantalla de seguimiento.

### 8.2 Revisión y decisión

1. La dirección abre la bandeja y filtra por estado.
2. Verifica documentos: los marca `validado` o `rechazado` con motivo.
3. Decide: aceptar, rechazar o lista de espera. El motivo es obligatorio salvo al aceptar.
4. Se registra la decisión y se emite el evento de notificación.
5. Si se acepta, se emite la carta.

### 8.3 Carta y respuesta de la familia

1. La familia consulta el estado con su código y abre la carta.
2. La imprime o la acepta en pantalla; la aceptación queda con fecha.
3. Si la rechaza, se registra el motivo y la solicitud pasa a `no_matriculada`.

### 8.4 Matrícula

1. La dirección abre la solicitud aceptada y pulsa "Matricular".
2. Elige año (1..7) y casa; confirma.
3. En una transacción se crea la matrícula, la cuenta (o se vincula la existente) y el perfil con
   la casa.
4. La solicitud pasa a `matriculada` y la cuenta queda lista para iniciar sesión.

### 8.5 Seguimiento sin cuenta

1. El tutor envía código + correo por `POST`.
2. Si coinciden, la verificación se guarda en la sesión y puede ver estado, documentos y carta.
3. Si no coinciden, mensaje genérico y contador de intentos.

---

## 9. Rutas y pantallas propuestas

| Ruta | Nombre | Acceso | Pantalla |
|---|---|---|---|
| `/admisiones/` | `admissions_apply` | público | Formulario de solicitud |
| `/admisiones/borrador/` | `admissions_save_draft` | público | Guardado del borrador |
| `/admisiones/seguimiento/` | `admissions_track` | público | Formulario código + correo |
| `/admisiones/mi-solicitud/` | `admissions_status` | sesión verificada | Estado, documentos y carta |
| `/admisiones/mi-solicitud/documentos/` | `admissions_upload` | sesión verificada | Carga de documentos |
| `/admisiones/mi-solicitud/carta/` | `admissions_letter` | sesión verificada | Carta imprimible |
| `/admisiones/gestion/` | `admissions_inbox` | dirección | Bandeja con filtros |
| `/admisiones/gestion/<id>/` | `admissions_detail` | dirección | Ficha y auditoría |
| `/admisiones/gestion/<id>/decidir/` | `admissions_decide` | dirección | Decisión |
| `/admisiones/gestion/<id>/matricular/` | `admissions_enrol` | dirección | Asignación de año y casa |

Convenciones: rutas en español, nombres de patrón en inglés, identificadores internos numéricos. El
código de seguimiento **no** aparece como parámetro de ruta.

---

## 10. Contratos con otros módulos

### 10.1 Con Estudiantes

- Al matricular, Admisiones crea `StudentProfile` con la casa asignada.
- `academic_year` y `grade` viven en `Enrolment`; el módulo de estudiantes debe adoptarlos cuando
  amplíe el perfil. Mientras tanto, la ficha del estudiante en Admisiones es la fuente del año.
- Admisiones **no** edita datos académicos ni calificaciones.

### 10.2 Con Lechuzas (mensajería)

Evento `admission.decided`, con carga mínima:

| Dato | Obligatorio |
|---|---|
| `application_id`, `academic_year` | sí |
| `state` (`aceptada`, `rechazada`, `lista_espera`, `matriculada`) | sí |
| `applicant_name`, `guardian_email` | sí |
| `letter_number` | solo si se emitió carta |
| `decided_at` | sí |

Reglas: el evento se emite una vez por decisión; el reintento es idempotente por
`(application_id, state, decided_at)`; Admisiones no envía correo propio (RN-11-23).

### 10.3 Con Portal

- El botón "Admisiones" del hero apunta a `/admisiones/` (D-11-15).
- El portal no reimplementa el formulario ni muestra datos de aspirantes.

### 10.4 Con Autenticación

- No se modifica `login_view`.
- La cuenta se crea con el grupo `estudiante` y contraseña temporal; el cambio de contraseña en el
  primer ingreso queda como decisión abierta `P-11-05`.

---

## 11. Fuera de alcance

- Landing, historia y páginas de casas (módulo Portal).
- Materias, horarios y calendario (módulo Académico).
- Envío real de mensajes (módulo Lechuzas).
- Pagos, becas o matrícula económica.
- Datos médicos o de enfermería.
- Cupos automáticos y cierre de año por cupo (decisión `P-11-01`).
- Exportación de listados y gráficas (módulo Reportes).
- API REST, integración con sistemas externos y traducción de la interfaz.

---

## 12. Trazabilidad

| Historia | Requerimientos | Reglas | Issue |
|---|---|---|---|
| HU-11-01 | RF-11-01, RF-11-02, RF-11-12 | RN-11-01 … RN-11-07 | I-11-04, I-11-07 |
| HU-11-02 | RF-11-01 | RN-11-11, RN-11-22 | I-11-04 |
| HU-11-03 | RF-11-03 | RN-11-08 … RN-11-10 | I-11-05 |
| HU-11-04 | RF-11-04, RF-11-13 | RN-11-11 … RN-11-13 | I-11-04 |
| HU-11-05 | RF-11-07, RF-11-08 | RN-11-14 … RN-11-16 | I-11-08 |
| HU-11-06 | RF-11-05 | RN-11-21 | I-11-06 |
| HU-11-07 | RF-11-12 | RN-11-01, RN-11-02, RN-11-07 | I-11-07 |
| HU-11-08 | RF-11-06, RF-11-14 | RN-11-05, RN-11-06, RN-11-21, RN-11-24 | I-11-07 |
| HU-11-09 | RF-11-09 | RN-11-17, RN-11-19 | I-11-09 |
| HU-11-10 | RF-11-09 | RN-11-18 | I-11-09 |
| HU-11-11 | RF-11-10 | RN-11-21 | I-11-10 |
| HU-11-12 | RF-11-11 | RN-11-23 | I-11-11 |

---

## 13. Decisiones abiertas

| ID | Pregunta | Propuesta vigente | Responsable |
|---|---|---|---|
| P-11-01 | ¿Los cupos por año bloquean la aprobación? | No en esta versión: son informativos y la lista de espera es manual | `kynalil` |
| P-11-02 | ¿"Enviada"/"Aceptada" del documento significan carta enviada y familia aceptó? | Sí, como en §6 | `Jhonwawe` |
| P-11-03 | ¿Los cuatro documentos de `RN-11-07` son los definitivos? | Sí; ampliar solo con nueva regla | `kynalil` |
| P-11-04 | ¿Puede reaplicar un aspirante rechazado? | Sí, al año siguiente con una solicitud nueva | `Jhonwawe` |
| P-11-05 | ¿Cómo recibe la familia la contraseña temporal? | Se muestra una vez al personal al matricular y se envía por lechuzas | `kynalil` |
| P-11-06 | ¿Cuánto se conservan las solicitudes no matriculadas? | 3 años, luego se archivan sin borrar | `Jhonwawe` |
