## Why

Hoy SIG-Hogwarts muestra "Eventos" en el menú de casi todos los roles, pero no existe calendario, ni anuncios, ni un canal interno de mensajes: cada aviso del colegio se pierde fuera del sistema. Este cambio especifica el módulo 10 (Eventos, ceremonias y comunicaciones), que además ofrece servicios a otros módulos (Biblioteca, Quidditch, Enfermería, Conserjería, Dashboard), por lo que su contrato debe quedar acordado antes de crear migraciones (`Context/modulos.md`, orden de integración 6).

Fuentes (elaboradas por Santiago Cardona): requerimientos en `Context/modulos/eventos-comunicaciones/1-requerimientos.md` y épicas con historias de usuario en `Context/modulos/eventos-comunicaciones/2-epicas-historias-usuario.md`.

## What Changes

- **Calendario escolar** (EP-EVT-01; RF-EVT-01 a 06 y RF-EVT-08): creación, edición y cancelación de eventos con tipo, fechas, lugar y público; vistas de mes y de lista filtradas por el público del usuario; próximos eventos en el dashboard.
- **Ceremonias** (EP-EVT-02; RF-EVT-07): eventos de tipo "ceremonia" con subtipo y programa ordenado por hora, creados solo por `director` y `subdirector`.
- **Anuncios institucionales** (EP-EVT-03; RF-EVT-09 a 12): anuncios con público y vigencia, fijados, y marcados como públicos para la landing.
- **Lechuzas** (EP-EVT-04; RF-EVT-13 a 20, RNF-EVT-03): mensajería interna a personas y a grupos, bandejas de entrada, enviados y archivadas, búsqueda, respuesta y envío automático desde otros módulos.
- **Estados de lectura** (EP-EVT-05; RF-EVT-21 a 25): leído/no leído por destinatario, contador de no leídas en la barra superior, confirmación de lectura para el remitente y lectura de anuncios.
- **Permisos y trazabilidad** (EP-EVT-06; §3, RNF-EVT-01, RNF-EVT-02): matriz de permisos por rol centralizada, autoría y fechas registradas, respuestas 403/404 ante accesos no permitidos, y contrato de servicios para otros módulos (§8).
- Requerimientos no funcionales transversales: pruebas automáticas (RNF-EVT-04), migraciones y datos de ejemplo (RNF-EVT-05), interfaz AdminLTE en español usable en móvil (RNF-EVT-06) y fechas con zona horaria (RNF-EVT-07).

No incluye: correo real, SMS, push, chat en tiempo real, un nuevo sistema de roles ni la sección pública de Noticias (módulo 1).

## Capabilities

### New Capabilities

- `eventos/calendario`: eventos escolares con público, tipos, vistas de mes y lista, filtros, cancelación y próximos eventos en el dashboard.
- `eventos/ceremonias`: ceremonias como tipo especial de evento con subtipo y programa de momentos.
- `eventos/anuncios`: anuncios institucionales con público, vigencia, fijado y publicación en la landing.
- `eventos/lechuzas`: mensajería interna (Owl Post) a personas y grupos, bandejas, archivo, búsqueda, respuesta y envío automático desde otros módulos.
- `eventos/estados-lectura`: estado leído/no leído por destinatario, contador de no leídas, confirmaciones de lectura y lectura de anuncios.
- `eventos/permisos-trazabilidad`: matriz de permisos por rol, privacidad, autoría y contrato de servicios del módulo para el resto del sistema.

### Modified Capabilities

<!-- Ninguna: no existen specs previas en openspec/specs/. -->

## Impact

- **Código nuevo**: apps Django del módulo (modelos, controladores, URLs, plantillas, permisos, pruebas y migraciones); ver `design.md`.
- **Código existente afectado**: `templates/base.html` (contador de lechuzas no leídas), `templates/dashboard.html` (próximos eventos y anuncios vigentes), `settings.py` (registro de apps y context processor) y `urls.py` (rutas del módulo).
- **Dependencias**: grupos de Django definidos en `ROLE_DATA` y `StudentProfile.house` (ya existen en el código base).
- **Requisitos abiertos**: algunos dependen de *Perfiles y permisos*, que entrega el módulo 2 *Estudiantes y profesores* (rama `feature/estudiantes-profesores`): la casa asignada al jefe de casa, el año académico y la relación profesor–estudiante. Están marcados como "Dependencia abierta" en las specs y agrupados al final de `tasks.md`; ver `design.md` › Dependencias abiertas (DEP-EVT-01 a DEP-EVT-03).
- **Consumidores**: módulos 1 (anuncios públicos), 5 (entrega de la Copa como ceremonia), 6, 8 y 9 (lechuzas automáticas), 7 (eventos deportivos) y 12 (dashboard).
