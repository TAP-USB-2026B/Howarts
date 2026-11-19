# Épicas — Admisiones

## EP-11 · Admisiones

**Objetivo:** gestionar el ingreso de nuevos estudiantes desde la solicitud pública hasta la
matrícula, con estados, documentación, decisiones trazables, carta de admisión y asignación de año
y casa.

**Valor para el colegio:** convierte un proceso hoy inexistente en un flujo controlado, auditable y
consultable por la familia, sin crear cuentas ni tocar el sistema de autenticación.

**Actores:** aspirante y su tutor (público), `director`, `subdirector` y, como consumidores, los
módulos de estudiantes, casas y lechuzas.

**Fuente:** `Context/modulos.md` §11; `Context/especificacion.md` §14 y §7.

**Dependencias:** portal público (layout y botón), usuarios y grupos existentes, `StudentProfile` y
`HOUSE_DATA`.

**Criterios de cierre de la épica** (los exige `modulos.md`):

1. El flujo va de solicitud a matrícula con estados explícitos.
2. Las validaciones (edad, documentación, duplicados) se aplican en el servidor.
3. El acceso está diferenciado entre aspirante y personal administrativo.

---

## EP-11-A · Solicitud pública

**Resultado esperado:** que una familia pueda presentar la solicitud sin cuenta, guardar un
borrador, subir sus documentos y consultar el estado con un código.

| Aspecto | Detalle |
|---|---|
| Historias | HU-11-01, HU-11-02, HU-11-03, HU-11-04 |
| Requerimientos | RF-11-01 … RF-11-04, RF-11-13 |
| Issues | I-11-04, I-11-05 |
| Reglas | RN-11-01 … RN-11-13, RN-11-16 |

**Criterio de aceptación de la épica:** una persona sin cuenta completa la solicitud, recibe un
código, vuelve días después y consulta su estado sin exponer datos de nadie más.

---

## EP-11-B · Revisión y decisión

**Resultado esperado:** que la dirección vea todas las solicitudes en un solo lugar, verifique
requisitos y decida con motivo, dejando rastro de cada cambio.

| Aspecto | Detalle |
|---|---|
| Historias | HU-11-06, HU-11-07, HU-11-08, HU-11-11 |
| Requerimientos | RF-11-05, RF-11-06, RF-11-10, RF-11-12, RF-11-14 |
| Issues | I-11-06, I-11-07, I-11-10 |
| Reglas | RN-11-02 … RN-11-06, RN-11-14, RN-11-15, RN-11-21, RN-11-24 |

**Criterio de aceptación de la épica:** la dirección aprueba una solicitud y, al consultar el
histórico, ve quién decidió, cuándo, de qué estado a cuál y con qué motivo.

---

## EP-11-C · Carta y matrícula

**Resultado esperado:** que una solicitud aprobada se convierta en un estudiante con año, casa,
cuenta y perfil, con carta de admisión de por medio.

| Aspecto | Detalle |
|---|---|
| Historias | HU-11-05, HU-11-09, HU-11-10, HU-11-12 |
| Requerimientos | RF-11-07 … RF-11-09, RF-11-11 |
| Issues | I-11-08, I-11-09, I-11-11 |
| Reglas | RN-11-14 … RN-11-19, RN-11-23 |

**Criterio de aceptación de la épica:** un aspirante aceptado recibe su carta, la acepta, se
matricula en un año y una casa, y puede iniciar sesión con la cuenta creada, sin duplicados aunque
la operación se repita.

---

## Mapa de historias por épica

| Épica | Historias |
|---|---|
| EP-11-A | HU-11-01, HU-11-02, HU-11-03, HU-11-04 |
| EP-11-B | HU-11-06, HU-11-07, HU-11-08, HU-11-11 |
| EP-11-C | HU-11-05, HU-11-09, HU-11-10, HU-11-12 |
