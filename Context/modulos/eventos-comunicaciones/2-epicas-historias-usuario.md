# Módulo 10 — Eventos, ceremonias y comunicaciones — Épicas e historias de usuario

> Épicas, historias de usuario (HU) y criterios de aceptación del módulo. Autor: Santiago Cardona.
> Los requerimientos (RF/RNF) que cita cada épica están en [1-requerimientos.md](1-requerimientos.md). Las especificaciones están en `openspec/changes/agregar-modulo-eventos-comunicaciones/`.


## EP-EVT-01 — Calendario escolar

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

## EP-EVT-02 — Ceremonias

Objetivo: organizar las ceremonias del año con su programa. (RF-EVT-07)

- **HU-EVT-02.1** Como Director quiero crear la ceremonia de Selección con su programa.
- **HU-EVT-02.2** Como estudiante quiero ver el programa de una ceremonia.

Criterios de aceptación:
- Una ceremonia es un evento de tipo "ceremonia" y aparece en el calendario como cualquier otro.
- Los momentos del programa se muestran en orden de hora.
- Solo `director` y `subdirector` crean ceremonias.

## EP-EVT-03 — Anuncios institucionales

Objetivo: comunicar avisos generales sin mandar un mensaje a cada persona. (RF-EVT-09 a 12)

- **HU-EVT-03.1** Como Subdirector quiero publicar un anuncio para todo el colegio con fecha de vencimiento.
- **HU-EVT-03.2** Como jefe de casa quiero publicar un anuncio solo para mi casa.
- **HU-EVT-03.3** Como estudiante quiero ver los anuncios vigentes en mi dashboard.

Criterios de aceptación:
- Un anuncio vencido deja de aparecer en el dashboard.
- Los anuncios fijados aparecen primero.
- Solo los anuncios marcados como públicos llegan a la landing.

## EP-EVT-04 — Lechuzas (mensajería interna)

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

## EP-EVT-05 — Estados de lectura

Objetivo: saber qué se leyó y qué falta por leer. (RF-EVT-21 a 25)

- **HU-EVT-05.1** Como usuario quiero ver en la barra superior cuántas lechuzas tengo sin leer.
- **HU-EVT-05.2** Como Director quiero saber cuántos destinatarios leyeron un comunicado.
- **HU-EVT-05.3** Como usuario quiero marcar una lechuza como no leída para revisarla luego.

Criterios de aceptación:
- El contador baja al abrir una lechuza.
- La confirmación de lectura guarda fecha y hora.
- El contador se calcula en una sola consulta.

## EP-EVT-06 — Permisos y trazabilidad

Objetivo: que cada rol haga solo lo que le toca y que todo quede registrado. (RNF-EVT-01, RNF-EVT-02, sección 3 de 1-requerimientos.md)

- **HU-EVT-06.1** Como Director quiero ver quién creó un evento o anuncio y cuándo.
- **HU-EVT-06.2** Como líder del proyecto quiero una tabla de permisos en un solo lugar para mantenerla fácilmente.

Criterios de aceptación:
- Los permisos de la sección 3 de 1-requerimientos.md están en un solo módulo de código, no repartidos por las vistas.
- Cada acción no permitida devuelve 403 y tiene su prueba automática.

