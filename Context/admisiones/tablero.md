# Tablero — Admisiones

Estado del módulo. Se actualiza en cada PR: mover la fila y anotar la fecha. El detalle de cada issue
está en [`issues.md`](issues.md).

**Última actualización:** 2026-11-18
**Responsables:** `cccpxd` (principal), `Orteqk` y `Jhonwawe` (colaboradores)

## Columnas

| Estado | Significado |
|---|---|
| **Pendiente** | Definido, pero bloqueado por una dependencia |
| **Listo** | Cumple la Definition of Ready; se puede tomar |
| **En curso** | Alguien lo está trabajando en su rama |
| **En revisión** | PR abierto hacia `devops` |
| **Hecho** | Mergeado en `devops` y verificado en local |

## Definition of Ready

Un issue pasa a **Listo** cuando la especificación está aprobada, sus dependencias están hechas y
las decisiones abiertas que le afectan están cerradas.

## Estado actual

| ID | Issue | Estado | Responsable | Actualizado |
|---|---|---|---|---|
| I-11-01 | Aprobar especificación y backlog | **En revisión** | — | 2026-11-18 |
| I-11-02 | Modelo, migración y admin | Pendiente | — | — |
| I-11-03 | Acceso público y de gestión | Pendiente | — | — |
| I-11-04 | Formulario, borrador y seguimiento | Pendiente | — | — |
| I-11-05 | Documentos y almacenamiento | Pendiente | — | — |
| I-11-06 | Bandeja de revisión | Pendiente | — | — |
| I-11-07 | Estados y validaciones | Pendiente | — | — |
| I-11-08 | Carta de admisión | Pendiente | — | — |
| I-11-09 | Matrícula, cuenta y perfil | Pendiente | — | — |
| I-11-10 | Auditoría del proceso | Pendiente | — | — |
| I-11-11 | Notificación y pruebas E2E | Pendiente | — | — |

## Dependencias

```text
I-11-01 (docs)
   └─► I-11-02 (modelo)
         └─► I-11-03 (acceso)
               ├─► I-11-04 (formulario) ─► I-11-05 (documentos)   → M2
               └─► I-11-07 (estados)
                     ├─► I-11-06 (bandeja)                        → M3
                     ├─► I-11-10 (auditoría)                      → M3
                     ├─► I-11-08 (carta)                          → M4
                     └─► I-11-09 (matrícula) ─► I-11-11 (E2E)     → M4/M5
```

**Camino crítico:** I-11-01 → I-11-02 → I-11-03 → I-11-07 → I-11-09 → I-11-11.

I-11-02 e I-11-07 son los dos issues que detienen todo el módulo; conviene asignarlos primero.

## Hitos

| Hito | Issues | Criterio de salida | Tamaño acumulado |
|---|---|---|---|
| **M0 · Especificación aprobada** | I-11-01 | PR de docs mergeado y `P-11-*` cerradas | S |
| **M1 · Núcleo** | I-11-02, I-11-03, I-11-07 | Modelo migrado, accesos separados y transiciones probadas | M + S + M |
| **M2 · Solicitud pública** | I-11-04, I-11-05 | Una familia presenta la solicitud con documentos y consulta su estado | M + M |
| **M3 · Gestión** | I-11-06, I-11-10 | La dirección revisa, decide y ve el histórico | M + S |
| **M4 · Carta y matrícula** | I-11-08, I-11-09 | Un aceptado recibe carta, se matricula y entra al portal | S + M |
| **M5 · Cierre** | I-11-11 | El flujo completo pasa E2E y la notificación es idempotente | S |

**Total estimado:** 5 S + 6 M ≈ 25–40 días de una persona; con dos personas en paralelo, M1–M4
caben en unas cuatro semanas de trabajo efectivo.

## Decisiones que bloquean el avance

| Decisión | Bloquea | Estado |
|---|---|---|
| P-11-01 · Cupos por año bloqueantes | I-11-06, I-11-07 | Propuesta: informativos, lista de espera manual |
| P-11-02 · Lectura de los 4 estados del documento | I-11-07, I-11-08 | Propuesta: §6 de la especificación |
| P-11-03 · Documentos obligatorios definitivos | I-11-05, I-11-07 | Propuesta: identidad, nacimiento, foto y consentimiento |
| P-11-04 · Reaplicación tras rechazo | I-11-07 | Propuesta: sí, al año siguiente |
| P-11-05 · Entrega de la contraseña temporal | I-11-09, I-11-11 | Propuesta: se muestra una vez y se notifica |
| P-11-06 · Retención de no matriculados | I-11-02 | Propuesta: 3 años y archivar |

## Riesgos abiertos

| Riesgo | Impacto | Mitigación | Issue |
|---|---|---|---|
| `MEDIA_ROOT`/`MEDIA_URL` no existen y el cambio es global | Afecta a todo el proyecto | Añadirlos en un PR propio y avisar al equipo | I-11-05 |
| `StudentProfile` no tiene año académico | La matrícula guarda el año fuera del perfil | Contrato documentado; el módulo de estudiantes lo adopta | I-11-02 |
| Solo `director` tiene "Admisiones" en `ROLE_DATA` | Subdirector sin acceso | Añadir la entrada en la bandeja | I-11-06 |
| No hay CI ni pruebas y `db.sqlite3` está versionada | Regresiones y conflictos | Pruebas por issue; no commitear la base | I-11-01 |
| Lechuzas puede no estar listo | M5 se retrasa | Contrato congelado y prueba con emisor simulado | I-11-11 |
| Datos de menores en un sistema académico | Riesgo de privacidad | Consentimiento, minimización y acceso restringido | I-11-03 |
| `TIME_ZONE` global está en `UTC` | Fechas del proceso mostradas corridas | Mostrar en `America/Bogota` dentro del módulo | I-11-04 |

## Cómo actualizar este tablero

1. Al tomar un issue, cámbialo a **En curso** y escribe tu usuario.
2. Al abrir el PR, cámbialo a **En revisión** y enlaza el PR.
3. Al mergear, cámbialo a **Hecho** con la fecha y revisa si el siguiente pasa a **Listo**.
4. Si cambia el alcance, se actualiza primero la especificación y luego este tablero.
