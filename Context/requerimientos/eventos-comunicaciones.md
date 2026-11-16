# Módulo 10 — Eventos, ceremonias y comunicaciones

> Requerimientos y épicas del módulo de Eventos y comunicaciones de SIG-Hogwarts.
> Incluye el calendario escolar, las ceremonias, los anuncios y la mensajería interna por lechuzas (Owl Post).

## 1. Ficha del módulo

| Campo | Valor |
|---|---|
| Rama | `feature/eventos-comunicaciones` (creada desde `devops`) |
| PR destino | `devops` |
| Responsable principal (P) | Jose |
| Colaborador (C) | amigo jose |
| Dependencias | Perfiles y permisos existentes (grupos de Django, `ROLE_DATA`, `StudentProfile`) |
| Orden de integración | 6 (después de Biblioteca, Quidditch, Enfermería, Conserjería y Admisiones) |
| Fase del MVP | Lechuzas en Fase 1; Eventos en Fase 2 (`Context/especificacion.md` §21) |
| Apps Django sugeridas | `events`, `owl_post` y `notifications` (`Context/especificacion.md` §20) |

Fuentes: `Asignacion_Modulos_SIG-Hogwarts.xlsx` (hojas "Asignación" y "Módulos"), `Context/modulos.md` §10, `Context/especificacion.md` §2, §3 (Noticias), §13 (Lechuzas) y §21, `README.md` (Owl Post) y el código actual (`views.py`, `base.html`, `dashboard.html`).

## 2. Alcance

### Incluye

- Calendario escolar con eventos dirigidos a un público.
- Ceremonias como tipo especial de evento.
- Anuncios institucionales.
- Lechuzas: mensajería interna entre usuarios y a grupos.
- Estados de lectura y contador de mensajes no leídos.
- Permisos por rol y registro de autor, fecha y destinatarios.

### No incluye

- Correo electrónico real, SMS o notificaciones push. (Más adelante, Celery y Redis podrían enviar copias por correo; ver `devops`).
- Chat en tiempo real.
- Autenticación o un nuevo sistema de roles: se reutiliza el login y los grupos actuales.
- La sección pública de Noticias de la landing es del módulo 1; aquí solo se expone la consulta de anuncios públicos (sección 8).

## 3. Roles y permisos

Se usan los grupos ya definidos en `ROLE_DATA` (`Howarts_app/Howarts_app/views.py`). Hoy "Eventos" ya aparece en el menú de `director`, `subdirector`, `profesor`, `jefe_casa`, `prefecto`, `conserje` y `estudiante`.

| Rol (grupo) | Eventos y ceremonias | Anuncios | Lechuzas |
|---|---|---|---|
| `director` | Crea, edita y cancela cualquiera | Publica a todo el colegio | Envía a personas, roles, casas y a todo el colegio |
| `subdirector` | Crea, edita y cancela cualquiera | Publica a todo el colegio | Envía a personas, roles, casas y a todo el colegio |
| `profesor` | Crea eventos académicos | Publica a sus estudiantes | Envía a personas y a sus estudiantes |
| `jefe_casa` | Crea eventos de su casa | Publica a su casa | Envía a personas y a su casa |
| `prefecto` | Consulta | Consulta | Envía a personas |
| `bibliotecario`, `conserje`, `enfermero` | Consulta | Consulta | Envía a personas (lechuzas de su área) |
| `estudiante` | Consulta los eventos de su público | Consulta | Envía a personas |

Regla general: cada usuario solo ve eventos, anuncios y lechuzas dirigidos a él (por persona, rol, casa o "todo el colegio"). Toda vista privada usa `@login_required` y comprueba el permiso en el servidor.

## 4. Requerimientos funcionales

### Eventos y ceremonias

| ID | Requerimiento | Prioridad |
|---|---|---|
| RF-EVT-01 | Los roles autorizados pueden crear un evento con título, descripción, tipo, fecha y hora de inicio y fin, y lugar. | Alta |
| RF-EVT-02 | Un evento se dirige a un público: todo el colegio, uno o varios roles, una o varias casas, o un año académico. | Alta |
| RF-EVT-03 | Los tipos de evento son: académico, ceremonia, deportivo, social e institucional. | Alta |
| RF-EVT-04 | El usuario ve el calendario en vista de mes y en vista de lista, solo con los eventos de su público. | Alta |
| RF-EVT-05 | El usuario puede filtrar el calendario por tipo y por casa. | Media |
| RF-EVT-06 | El autor o un rol superior puede editar o cancelar un evento; un evento cancelado sigue visible marcado como cancelado. | Media |
| RF-EVT-07 | Una ceremonia tiene además un subtipo (Selección, banquete de bienvenida, banquete de fin de curso, entrega de la Copa, otra) y un programa con sus momentos. | Media |
| RF-EVT-08 | El dashboard muestra los próximos eventos del usuario. | Media |

### Anuncios

| ID | Requerimiento | Prioridad |
|---|---|---|
| RF-EVT-09 | Los roles autorizados pueden publicar un anuncio con título, texto, público y fechas de vigencia. | Alta |
| RF-EVT-10 | Un anuncio puede fijarse para que aparezca primero. | Baja |
| RF-EVT-11 | El dashboard muestra los anuncios vigentes del usuario. | Alta |
| RF-EVT-12 | Un anuncio puede marcarse como público para mostrarse en la sección de Noticias de la landing. | Baja |

### Lechuzas

| ID | Requerimiento | Prioridad |
|---|---|---|
| RF-EVT-13 | Un usuario puede enviar una lechuza con asunto, mensaje y tipo a una o varias personas. | Alta |
| RF-EVT-14 | Los roles autorizados pueden enviar una lechuza a un grupo (rol, casa o todo el colegio); cada destinatario recibe su copia. | Alta |
| RF-EVT-15 | Los tipos de lechuza son: académica, administrativa, familiar, biblioteca y disciplina. | Alta |
| RF-EVT-16 | El usuario tiene bandeja de entrada y de enviados. | Alta |
| RF-EVT-17 | El usuario puede archivar y desarchivar lechuzas recibidas. | Media |
| RF-EVT-18 | El usuario puede buscar lechuzas por texto, remitente, tipo y fecha. | Media |
| RF-EVT-19 | El usuario puede responder una lechuza. | Media |
| RF-EVT-20 | Otros módulos pueden enviar lechuzas automáticas (por ejemplo, biblioteca o disciplina) mediante una función del módulo. | Media |

### Estados de lectura

| ID | Requerimiento | Prioridad |
|---|---|---|
| RF-EVT-21 | Cada lechuza tiene estado leído o no leído por destinatario; se marca leída al abrirla. | Alta |
| RF-EVT-22 | La barra superior (`base.html`) muestra el número de lechuzas no leídas. | Alta |
| RF-EVT-23 | El remitente ve cuántos destinatarios leyeron su lechuza y, en envíos a una persona, cuándo la leyó. | Media |
| RF-EVT-24 | El usuario puede marcar una lechuza como no leída. | Baja |
| RF-EVT-25 | Los anuncios también registran si el usuario ya los vio. | Baja |

## 5. Requerimientos no funcionales

| ID | Requerimiento |
|---|---|
| RNF-EVT-01 | **Trazabilidad**: eventos, anuncios y lechuzas guardan autor, fecha de creación y destinatarios. Una lechuza enviada no se puede editar. |
| RNF-EVT-02 | **Privacidad**: un usuario nunca ve lechuzas de otro; se valida en el servidor (error 404 o 403). |
| RNF-EVT-03 | **Rendimiento**: un envío a todo el colegio (unos 1.250 estudiantes según el dashboard) se resuelve en una sola operación masiva, sin una consulta por destinatario. |
| RNF-EVT-04 | **Pruebas**: hay pruebas automáticas de permisos por rol, de la regla de público y de los estados de lectura. |
| RNF-EVT-05 | **Migraciones**: el PR incluye las migraciones; los datos de ejemplo van en una migración o comando aparte, como `seed_users`. |
| RNF-EVT-06 | **Interfaz**: se usa el layout existente (`base.html`, AdminLTE 4) y el tema de casa del estudiante; textos en español; el calendario es usable en móvil. |
| RNF-EVT-07 | **Fechas**: se guardan con zona horaria (`USE_TZ = True`) y se muestran en la hora local del colegio. |

## 6. Épicas e historias de usuario

### EP-EVT-01 — Calendario escolar

Objetivo: que cada persona sepa qué pasa en el colegio y cuándo. (RF-EVT-01 a 06, RF-EVT-08)

- **HU-EVT-01.1** Como profesor quiero crear un evento académico para mis estudiantes.
- **HU-EVT-01.2** Como jefe de casa quiero crear un evento solo para mi casa.
- **HU-EVT-01.3** Como estudiante quiero ver el calendario del mes con los eventos que me tocan.
- **HU-EVT-01.4** Como usuario quiero filtrar el calendario por tipo de evento.
- **HU-EVT-01.5** Como Director quiero cancelar un evento y que todos vean que se canceló.

Criterios de aceptación:
- La fecha de fin no puede ser anterior a la de inicio.
- Un estudiante de Slytherin no ve un evento dirigido solo a Gryffindor.
- Un profesor no puede crear un evento para todo el colegio.
- El dashboard muestra como máximo los 5 próximos eventos.

### EP-EVT-02 — Ceremonias

Objetivo: organizar las ceremonias del año con su programa. (RF-EVT-07)

- **HU-EVT-02.1** Como Director quiero crear la ceremonia de Selección con su programa.
- **HU-EVT-02.2** Como estudiante quiero ver el programa de una ceremonia.

Criterios de aceptación:
- Una ceremonia es un evento de tipo "ceremonia" y aparece en el calendario como cualquier otro.
- Los momentos del programa se muestran en orden de hora.
- Solo `director` y `subdirector` crean ceremonias.

### EP-EVT-03 — Anuncios institucionales

Objetivo: comunicar avisos generales sin mandar un mensaje a cada persona. (RF-EVT-09 a 12)

- **HU-EVT-03.1** Como Subdirector quiero publicar un anuncio para todo el colegio con fecha de vencimiento.
- **HU-EVT-03.2** Como jefe de casa quiero publicar un anuncio solo para mi casa.
- **HU-EVT-03.3** Como estudiante quiero ver los anuncios vigentes en mi dashboard.

Criterios de aceptación:
- Un anuncio vencido deja de aparecer en el dashboard.
- Los anuncios fijados aparecen primero.
- Solo los anuncios marcados como públicos llegan a la landing.

### EP-EVT-04 — Lechuzas (mensajería interna)

Objetivo: dar al colegio un canal interno de mensajes. (RF-EVT-13 a 20)

- **HU-EVT-04.1** Como estudiante quiero enviar una lechuza a un profesor.
- **HU-EVT-04.2** Como jefe de casa quiero enviar una lechuza a todos los estudiantes de mi casa.
- **HU-EVT-04.3** Como usuario quiero ver mi bandeja de entrada y mis enviados.
- **HU-EVT-04.4** Como usuario quiero archivar lechuzas viejas para mantener limpia la bandeja.
- **HU-EVT-04.5** Como usuario quiero buscar una lechuza por texto o remitente.
- **HU-EVT-04.6** Como Bibliotecario quiero que el sistema envíe una lechuza automática cuando un préstamo vence.

Criterios de aceptación:
- Una lechuza sin destinatarios o sin asunto no se envía.
- Un estudiante no puede enviar lechuzas a una casa ni a todo el colegio.
- Archivar no borra: la lechuza sigue disponible en "Archivadas".
- La función para otros módulos (RF-EVT-20) recibe remitente, destinatarios, tipo, asunto y mensaje, y está documentada en el README del módulo.

### EP-EVT-05 — Estados de lectura

Objetivo: saber qué se leyó y qué falta por leer. (RF-EVT-21 a 25)

- **HU-EVT-05.1** Como usuario quiero ver en la barra superior cuántas lechuzas tengo sin leer.
- **HU-EVT-05.2** Como Director quiero saber cuántos destinatarios leyeron un comunicado.
- **HU-EVT-05.3** Como usuario quiero marcar una lechuza como no leída para revisarla luego.

Criterios de aceptación:
- El contador baja al abrir una lechuza.
- La confirmación de lectura guarda fecha y hora.
- El contador se calcula en una sola consulta.

### EP-EVT-06 — Permisos y trazabilidad

Objetivo: que cada rol haga solo lo que le toca y que todo quede registrado. (RNF-EVT-01, RNF-EVT-02, sección 3)

- **HU-EVT-06.1** Como Director quiero ver quién creó un evento o anuncio y cuándo.
- **HU-EVT-06.2** Como líder del proyecto quiero una tabla de permisos en un solo lugar para mantenerla fácilmente.

Criterios de aceptación:
- Los permisos de la sección 3 están en un solo módulo de código, no repartidos por las vistas.
- Cada acción no permitida devuelve 403 y tiene su prueba automática.

## 7. Modelo de datos propuesto

Propuesta inicial; se ajusta al implementar.

| Entidad | Campos principales | Relaciones |
|---|---|---|
| `Evento` | título, descripción, tipo, inicio, fin, lugar, cancelado | autor (usuario); N a N con `Publico` |
| `Ceremonia` | subtipo | 1 a 1 con `Evento` |
| `MomentoCeremonia` | hora, título, descripción | N a 1 con `Ceremonia` |
| `Publico` | alcance (todo el colegio, rol, casa, año), valor | Reutilizable por `Evento` y `Anuncio` |
| `Anuncio` | título, texto, vigente desde, vigente hasta, fijado, es público | autor; N a N con `Publico` |
| `LecturaAnuncio` | fecha de lectura | N a 1 con `Anuncio`; N a 1 con usuario |
| `Lechuza` | asunto, mensaje, tipo, fecha de envío, es automática | remitente (usuario); 0..1 con `Lechuza` (respuesta a) |
| `EntregaLechuza` | leída, fecha de lectura, archivada | N a 1 con `Lechuza`; N a 1 con usuario destinatario |

`Publico` resuelve el alcance usando los grupos de Django (rol) y `StudentProfile.house` (casa). El año académico se añade cuando el módulo 2 lo tenga. Siguiendo `models/README.md`, cada modelo va en su propio archivo.

## 8. Dependencias e integración

Este módulo da servicios a otros, así que su contrato debe acordarse antes de crear migraciones (`Context/modulos.md`, "Orden recomendado de integración").

| Módulo | Relación |
|---|---|
| 2. Estudiantes y profesores | Usa `StudentProfile` (casa) y, cuando exista, el año académico y la relación profesor–estudiante. |
| 1. Portal público | Consume los anuncios marcados como públicos para la sección Noticias. |
| 5. Puntos y Copa | La entrega de la Copa es una ceremonia. |
| 6. Biblioteca | Envía lechuzas automáticas de tipo "biblioteca" (RF-EVT-20). |
| 7. Quidditch | Publica partidos y entrenamientos como eventos de tipo "deportivo" (dependencia declarada en el Excel). |
| 8. Enfermería | Puede enviar lechuzas al confirmar citas o emitir incapacidades. |
| 9. Conserjería y disciplina | Envía lechuzas de tipo "disciplina" y consulta eventos (dependencia declarada en el Excel). |
| 12. Dashboard y reportes | Consume los próximos eventos, los anuncios vigentes y el contador de no leídas. |

Contrato mínimo que este módulo ofrece a los demás:
- Consultar los eventos visibles para un usuario en un rango de fechas.
- Crear un evento desde otro módulo (por ejemplo, un partido de Quidditch).
- Enviar una lechuza desde otro módulo (RF-EVT-20).
- Contar las lechuzas no leídas de un usuario.

## 9. Preguntas abiertas para el líder (Orteqk)

1. **Lechuzas familiares**: las familias no tienen usuario en el sistema. ¿Se deja el tipo pero solo para mensajes del colegio *sobre* la familia, se simula un usuario "familia", o se deja fuera?
2. ¿Los estudiantes pueden enviarse lechuzas entre sí, o solo a personal del colegio?
3. ¿Hace falta moderación (por ejemplo, que un prefecto apruebe anuncios de estudiantes)?
4. La hoja "Módulos" del Excel dice "sin asignar" en Eventos y `Context/modulos.md` sugiere a `Fernanda32k`, `Orteqk` y `violetav248`. Según la hoja "Asignación", el principal es Jose y el colaborador es amigo jose. Conviene actualizar `modulos.md`.
5. Faltan los usuarios de GitHub de Jose y de amigo jose para poder asignarles los PR.
