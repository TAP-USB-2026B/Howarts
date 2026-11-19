# Historias de usuario — Admisiones

Formato: *Como \<actor\> quiero \<acción\> para \<valor\>*. Cada historia tiene criterios de
aceptación verificables (`CA-nn.m`) que se convierten en pruebas automatizadas.

Identificadores y glosario: [`README.md`](README.md). Reglas de negocio: [`especificacion.md`](especificacion.md) §2.

---

## HU-11-01 · Presentar una solicitud de ingreso

| | |
|---|---|
| **Épica** | EP-11-A |
| **Actores** | aspirante / tutor (público) |
| **Prioridad** | Alta |
| **Req.** | RF-11-01, RF-11-02, RF-11-12 |
| **Issue** | I-11-04, I-11-07 |

Como familia quiero presentar la solicitud de ingreso en línea para no tener que hacerlo en papel ni
crear una cuenta.

**Criterios de aceptación**

- **CA-01.1** Cuando alguien abre `/admisiones/` sin sesión, entonces ve el formulario completo sin
  que se le pida iniciar sesión.
- **CA-01.2** Cuando se envían datos incompletos, entonces el formulario indica cada campo que falta
  y conserva lo ya escrito.
- **CA-01.3** Cuando el aspirante cumple 11 años después del 1 de septiembre del año de ingreso,
  entonces se muestra el mensaje de edad y el envío queda bloqueado.
- **CA-01.4** Cuando se envía correctamente, entonces la solicitud queda `enviada` y se muestra el
  código de seguimiento una sola vez, con instrucciones para guardarlo.
- **CA-01.5** Cuando faltan documentos obligatorios o el consentimiento, entonces el envío se
  rechaza indicando exactamente qué falta.
- **CA-01.6** Cuando ya existe una solicitud del mismo documento para ese año, entonces se avisa y
  no se crea una segunda.

---

## HU-11-02 · Guardar el borrador y retomarlo

| | |
|---|---|
| **Épica** | EP-11-A |
| **Actores** | aspirante / tutor |
| **Prioridad** | Media |
| **Req.** | RF-11-01 |
| **Issue** | I-11-04 |

Como tutor quiero guardar la solicitud a medias y volver otro día para no perder lo que ya escribí.

**Criterios de aceptación**

- **CA-02.1** Cuando se guarda sin enviar, entonces la solicitud queda en `borrador` y no cuenta
  como presentada.
- **CA-02.2** Cuando se retoma con código + correo del tutor, entonces se recuperan los datos y los
  documentos ya cargados.
- **CA-02.3** Cuando se consulta un borrador ajeno (otro correo), entonces la respuesta es genérica y
  no muestra datos.
- **CA-02.4** Cuando pasan 90 días sin cambios, entonces el borrador pasa a `abandonada` y no se
  elimina.
- **CA-02.5** Cuando el tutor intenta cambiar el documento del aspirante a otro ya existente, entonces
  se rechaza por duplicado.

---

## HU-11-03 · Adjuntar la documentación obligatoria

| | |
|---|---|
| **Épica** | EP-11-A |
| **Actores** | aspirante / tutor |
| **Prioridad** | Alta |
| **Req.** | RF-11-03 |
| **Issue** | I-11-05 |

Como tutor quiero subir los documentos del aspirante para completar el expediente sin llevarlos
físicamente.

**Criterios de aceptación**

- **CA-03.1** Cuando se sube un PDF, JPG o PNG de hasta 5 MB, entonces el archivo se guarda y queda
  `pendiente` de verificación.
- **CA-03.2** Cuando se sube un ejecutable o un archivo de más de 5 MB, entonces se rechaza con un
  mensaje claro y no se guarda nada.
- **CA-03.3** Cuando se sube un nombre con rutas o caracteres especiales, entonces se sanea y se
  conserva el nombre original solo como dato.
- **CA-03.4** Cuando un documento se reemplaza, entonces el anterior queda como histórico y el nuevo
  vuelve a `pendiente`.
- **CA-03.5** Cuando un documento se marca `rechazado`, entonces se exige un motivo y el tutor lo ve
  en el seguimiento.
- **CA-03.6** Cuando se intenta descargar un documento por URL directa sin permiso, entonces el
  sistema responde 403.

---

## HU-11-04 · Consultar el estado de mi solicitud

| | |
|---|---|
| **Épica** | EP-11-A |
| **Actores** | aspirante / tutor |
| **Prioridad** | Alta |
| **Req.** | RF-11-04, RF-11-13 |
| **Issue** | I-11-04 |

Como familia quiero consultar en qué va la solicitud con el código que recibí para no tener que
llamar al colegio.

**Criterios de aceptación**

- **CA-04.1** Cuando se envían código y correo correctos, entonces se ve el estado, la fecha del
  último cambio, la documentación pendiente y el enlace a la carta si existe.
- **CA-04.2** Cuando el código no existe o el correo no coincide, entonces el mensaje es genérico e
  idéntico en ambos casos.
- **CA-04.3** Cuando se hacen varios intentos fallidos seguidos, entonces se limita la frecuencia y
  se informa sin revelar datos.
- **CA-04.4** Cuando se ve el estado, entonces no aparecen notas internas, revisor ni valoraciones.
- **CA-04.5** Cuando se intenta listar solicitudes cambiando parámetros, entonces no existe ninguna
  pantalla que las enumere.

---

## HU-11-05 · Recibir y responder la carta de admisión

| | |
|---|---|
| **Épica** | EP-11-C |
| **Actores** | aspirante / tutor; sistema |
| **Prioridad** | Alta |
| **Req.** | RF-11-07, RF-11-08 |
| **Issue** | I-11-08 |

Como familia quiero recibir una carta de admisión formal y poder aceptarla en línea para confirmar
la plaza.

**Criterios de aceptación**

- **CA-05.1** Cuando una solicitud pasa a `aceptada`, entonces se emite una carta con número único
  `ADM-<año>-<secuencial>`, fecha, nombre del aspirante, año de ingreso y firma del director.
- **CA-05.2** Cuando la familia abre la carta desde el seguimiento, entonces puede verla e imprimirla
  con un diseño legible en papel.
- **CA-05.3** Cuando se intenta emitir carta para una solicitud no aceptada, entonces el sistema lo
  rechaza.
- **CA-05.4** Cuando se regenera la carta, entonces el número no cambia.
- **CA-05.5** Cuando la familia acepta, entonces se registra la fecha y la solicitud queda lista para
  matrícula; cuando rechaza, se pide motivo y pasa a `no_matriculada`.
- **CA-05.6** Cuando la carta ya fue respondida, entonces no se puede responder otra vez.

---

## HU-11-06 · Revisar y priorizar solicitudes

| | |
|---|---|
| **Épica** | EP-11-B |
| **Actores** | `director`, `subdirector` |
| **Prioridad** | Alta |
| **Req.** | RF-11-05 |
| **Issue** | I-11-06 |

Como dirección quiero una bandeja única con todas las solicitudes para revisarlas por orden de
llegada y no perder ninguna.

**Criterios de aceptación**

- **CA-06.1** Cuando se abre la bandeja, entonces se ven estado, año de ingreso, edad calculada y
  situación documental de cada solicitud.
- **CA-06.2** Cuando se filtran por estado, año o documento, entonces el resultado respeta los
  filtros aplicados.
- **CA-06.3** Cuando hay muchas solicitudes, entonces la lista está paginada y ordenada por
  antigüedad.
- **CA-06.4** Cuando un usuario de otro rol abre la bandeja, entonces recibe 403.
- **CA-06.5** Cuando se muestra el resumen, entonces aparecen los conteos por estado y los cupos
  informativos del año.

---

## HU-11-07 · Validar requisitos automáticamente

| | |
|---|---|
| **Épica** | EP-11-B |
| **Actores** | sistema; dirección |
| **Prioridad** | Alta |
| **Req.** | RF-11-12 |
| **Issue** | I-11-07 |

Como dirección quiero que el sistema señale edad, duplicados y documentación faltante para no
revisar a mano lo que se puede comprobar solo.

**Criterios de aceptación**

- **CA-07.1** Cuando la edad no cumple la regla del 1 de septiembre, entonces la ficha lo muestra
  como bloqueo y el envío no fue posible.
- **CA-07.2** Cuando existe otra solicitud del mismo documento y año, entonces la ficha lo marca
  como duplicado.
- **CA-07.3** Cuando falta un documento obligatorio, entonces la ficha indica cuál.
- **CA-07.4** Cuando falta el consentimiento del tutor, entonces la ficha lo marca como bloqueo.
- **CA-07.5** Cuando todos los requisitos se cumplen, entonces la ficha muestra "listo para revisar".

---

## HU-11-08 · Decidir sobre una solicitud

| | |
|---|---|
| **Épica** | EP-11-B |
| **Actores** | `director`, `subdirector` |
| **Prioridad** | Alta |
| **Req.** | RF-11-06, RF-11-14 |
| **Issue** | I-11-07 |

Como dirección quiero aprobar, rechazar o dejar en espera una solicitud dejando el motivo para que
la decisión sea explicable.

**Criterios de aceptación**

- **CA-08.1** Cuando se aprueba, entonces el motivo es opcional y el estado pasa a `aceptada`.
- **CA-08.2** Cuando se rechaza o se envía a lista de espera sin motivo, entonces el sistema lo
  exige y no cambia el estado.
- **CA-08.3** Cuando se decide sobre una solicitud en `borrador` o `matriculada`, entonces el
  sistema lo rechaza.
- **CA-08.4** Cuando se cambia una decisión anterior (por ejemplo `rechazada` → `aceptada`), entonces
  se exige motivo y queda registrado.
- **CA-08.5** Cuando se intenta una transición no permitida, entonces no cambia nada y se informa el
  error de negocio.
- **CA-08.6** Cuando la decisión se guarda, entonces aparece en el seguimiento de la familia sin
  notas internas.
- **CA-08.7** Cuando otro rol intenta decidir, entonces recibe 403.

---

## HU-11-09 · Asignar año y casa al matricular

| | |
|---|---|
| **Épica** | EP-11-C |
| **Actores** | `director`, `subdirector` |
| **Prioridad** | Alta |
| **Req.** | RF-11-09 |
| **Issue** | I-11-09 |

Como dirección quiero matricular a un aspirante aceptado asignándole año y casa para convertirlo en
estudiante del colegio.

**Criterios de aceptación**

- **CA-09.1** Cuando se abre la matrícula de una solicitud sin carta aceptada, entonces la acción no
  está disponible y el sistema lo explica.
- **CA-09.2** Cuando se elige un año fuera de 1..7 o una casa inexistente, entonces el sistema lo
  rechaza.
- **CA-09.3** Cuando se confirma, entonces la matrícula guarda año, casa, autor y fecha, y la
  solicitud pasa a `matriculada`.
- **CA-09.4** Cuando se repite la matrícula de la misma solicitud, entonces se devuelve la existente
  sin duplicar nada.
- **CA-09.5** Cuando un aspirante está `rechazado`, entonces no se puede matricular.

---

## HU-11-10 · Crear la cuenta y el perfil del estudiante

| | |
|---|---|
| **Épica** | EP-11-C |
| **Actores** | sistema |
| **Prioridad** | Alta |
| **Req.** | RF-11-09 |
| **Issue** | I-11-09 |

Como sistema quiero crear la cuenta y el perfil al matricular para que el estudiante pueda entrar
desde el primer día.

**Criterios de aceptación**

- **CA-10.1** Cuando se matricula, entonces se crea un usuario con el grupo `estudiante`, una
  contraseña temporal y un perfil con la casa asignada.
- **CA-10.2** Cuando ya existe un usuario con ese correo, entonces se vincula y no se duplica.
- **CA-10.3** Cuando falla cualquier paso, entonces no queda ni usuario ni perfil ni matrícula a
  medias.
- **CA-10.4** Cuando la cuenta se crea, entonces la contraseña temporal se muestra una vez al
  personal y se emite el evento de notificación.
- **CA-10.5** Cuando el estudiante inicia sesión, entonces ve el dashboard de su casa como cualquier
  otro estudiante.
- **CA-10.6** Cuando se consulta el perfil, entonces la casa coincide con la asignada en la
  matrícula.

---

## HU-11-11 · Auditar el histórico de una solicitud

| | |
|---|---|
| **Épica** | EP-11-B |
| **Actores** | `director`, `subdirector` |
| **Prioridad** | Media |
| **Req.** | RF-11-10 |
| **Issue** | I-11-10 |

Como dirección quiero ver todo lo que pasó con una solicitud para responder reclamos y sostener las
decisiones.

**Criterios de aceptación**

- **CA-11.1** Cuando se abre la ficha, entonces se listan las decisiones con estado anterior, estado
  nuevo, autor, fecha y motivo.
- **CA-11.2** Cuando se intenta editar o borrar una decisión, entonces no existe ninguna acción que
  lo permita, ni siquiera en el panel de administración.
- **CA-11.3** Cuando se consulta una solicitud antigua, entonces su histórico sigue completo.
- **CA-11.4** Cuando se revisan documentos, entonces la validación o el rechazo queda con autor y
  fecha.

---

## HU-11-12 · Notificar la decisión al aspirante

| | |
|---|---|
| **Épica** | EP-11-C |
| **Actores** | sistema |
| **Prioridad** | Media |
| **Req.** | RF-11-11 |
| **Issue** | I-11-11 |

Como sistema quiero avisar a la familia cuando hay una decisión para que no tenga que consultar a
ciegas.

**Criterios de aceptación**

- **CA-12.1** Cuando se registra una decisión, entonces se emite un evento con solicitante, año,
  estado, nombre, correo del tutor y fecha.
- **CA-12.2** Cuando la notificación falla, entonces la decisión sigue vigente y la notificación
  queda pendiente para reintento.
- **CA-12.3** Cuando se reenvía el mismo evento, entonces no se duplica la notificación.
- **CA-12.4** Cuando se emite el evento, entonces no se incluyen documentos ni notas internas.

---

## Resumen

| ID | Historia | Épica | Prioridad | Issues |
|---|---|---|---|---|
| HU-11-01 | Presentar solicitud | A | Alta | I-11-04, I-11-07 |
| HU-11-02 | Borrador y retomar | A | Media | I-11-04 |
| HU-11-03 | Documentación | A | Alta | I-11-05 |
| HU-11-04 | Consultar estado | A | Alta | I-11-04 |
| HU-11-05 | Carta de admisión | C | Alta | I-11-08 |
| HU-11-06 | Bandeja de revisión | B | Alta | I-11-06 |
| HU-11-07 | Validaciones | B | Alta | I-11-07 |
| HU-11-08 | Decidir | B | Alta | I-11-07 |
| HU-11-09 | Matricular | C | Alta | I-11-09 |
| HU-11-10 | Cuenta y perfil | C | Alta | I-11-09 |
| HU-11-11 | Auditoría | B | Media | I-11-10 |
| HU-11-12 | Notificación | C | Media | I-11-11 |
