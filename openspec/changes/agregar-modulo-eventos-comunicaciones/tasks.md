## 1. Estructura y configuración

- [ ] 1.1 Crear las apps `events`, `owl_post` y `notifications` con carpetas `models/`, `controllers/`, `services/`, `templates/` y `tests/`
- [ ] 1.2 Registrar las apps en `INSTALLED_APPS` e incluir sus `urls.py` en el `urls.py` principal
- [ ] 1.3 Escribir el README de cada app con su propósito y el contrato de servicios (vacío al inicio)

## 2. Permisos

- [ ] 2.1 Crear `events/permisos.py` con la matriz de roles de §3 y la función `puede(usuario, accion, publico)`, con las reglas que no dependen del módulo 2 (director, subdirector, consulta de todos los roles y lechuzas a personas)
- [ ] 2.2 Crear el decorador que devuelve 403 cuando `puede()` es falso y exigir `@login_required` en todas las vistas privadas
- [ ] 2.3 Pruebas de la matriz: una prueba por cada acción denegada (403) y por cada acción permitida de las reglas de 2.1

## 3. Público y calendario

- [ ] 3.1 Modelo `Publico` en su propio archivo con los alcances `todo`, `rol` y `casa` (los alcances `anio` y `estudiantes_profesor` están en el grupo 9)
- [ ] 3.2 Modelo `Evento` (título, descripción, tipo, inicio, fin, lugar, cancelado, autor, fechas de creación) con validación fin ≥ inicio y N a N con `Publico`
- [ ] 3.3 Servicio `eventos_visibles(usuario, desde, hasta)` resuelto en una sola consulta para los alcances `todo`, `rol` y `casa`
- [ ] 3.4 Formulario de creación/edición con tipo y público; `director` y `subdirector` eligen cualquier público disponible y los roles sin permiso reciben 403 (profesor y jefe de casa en el grupo 9)
- [ ] 3.5 Acción de cancelar (marca "Cancelado", no borra) para autor, director y subdirector
- [ ] 3.6 Vistas de calendario de mes y de lista, responsive, con filtros por tipo y casa
- [ ] 3.7 Servicio `crear_evento(...)` para otros módulos
- [ ] 3.8 Pruebas: fin < inicio rechazado, Slytherin no ve evento de Gryffindor (404 en detalle), profesor no crea para todo el colegio, estudiante no crea eventos, filtros no amplían visibilidad, cancelado sigue visible

## 4. Ceremonias

- [ ] 4.1 Modelos `Ceremonia` (subtipo, 1 a 1 con `Evento`) y `MomentoCeremonia` (hora, título, descripción, orden por hora)
- [ ] 4.2 Formulario de ceremonia con programa de momentos, restringido a director y subdirector
- [ ] 4.3 Vista de detalle con el programa ordenado por hora
- [ ] 4.4 Pruebas: subtipo obligatorio, momentos en orden de hora, jefe de casa recibe 403

## 5. Anuncios

- [ ] 5.1 Modelo `Anuncio` (título, texto, vigencia desde/hasta, fijado, es público, autor) con N a N con `Publico`
- [ ] 5.2 Formulario de publicación con validación de vigencia para `director` y `subdirector` (profesor y jefe de casa en el grupo 9)
- [ ] 5.3 Consulta de anuncios vigentes del usuario (fijados primero) y consulta de anuncios públicos vigentes para la landing (módulo 1)
- [ ] 5.4 Pruebas: anuncio vencido o futuro no aparece, fijados primero, solo públicos llegan a la landing, prefecto y estudiante reciben 403

## 6. Lechuzas

- [ ] 6.1 Modelos `Lechuza` (remitente, asunto, mensaje, tipo, fecha, es automática, respuesta a) y `EntregaLechuza` (destinatario, leída, fecha de lectura, archivada) con índices
- [ ] 6.2 Servicio `enviar_lechuza(...)` con validaciones (asunto y destinatarios obligatorios, tipo válido, grupo permitido por rol) y `bulk_create` en transacción; grupos de `director` y `subdirector` (roles, casas y todo el colegio)
- [ ] 6.3 Vistas de redactar, bandeja de entrada, enviados y archivadas, paginadas
- [ ] 6.4 Acciones archivar/desarchivar y responder (enlazada a la original)
- [ ] 6.5 Búsqueda por texto, remitente, tipo y fechas sobre las lechuzas propias
- [ ] 6.6 Bloquear edición y borrado de lechuzas enviadas (403/405)
- [ ] 6.7 Documentar `enviar_lechuza` en el README de `owl_post` con un ejemplo para Biblioteca
- [ ] 6.8 Pruebas: sin asunto o sin destinatario no se envía, estudiante no envía a casa/colegio, archivar no borra, lechuza ajena da 404, envío a todo el colegio con número acotado de consultas

## 7. Estados de lectura y notificaciones

- [ ] 7.1 Marcar como leída (con fecha y hora, solo la primera vez) al abrir; acción "marcar como no leída"
- [ ] 7.2 Servicio `contar_no_leidas(usuario)` y context processor en `notifications` registrado en `settings.py`
- [ ] 7.3 Mostrar el contador en la barra superior de `base.html`
- [ ] 7.4 Confirmación de lectura para el remitente ("leída por N de M" y fecha si hay un solo destinatario)
- [ ] 7.5 Modelo `LecturaAnuncio` y marca de anuncio nuevo/visto
- [ ] 7.6 Bloques del dashboard: 5 próximos eventos y anuncios vigentes
- [ ] 7.7 Pruebas: el contador baja al abrir, se calcula en una consulta (`assertNumQueries`), estados independientes por destinatario, máximo 5 eventos en el dashboard

## 8. Datos de ejemplo, migraciones y entrega

- [ ] 8.1 Generar migraciones iniciales de `events` y `owl_post`
- [ ] 8.2 Comando idempotente `seed_eventos` con eventos, ceremonia de Selección, anuncios y lechuzas de muestra
- [ ] 8.3 Revisar textos en español, etiquetas de formularios y vista móvil con el tema de casa
- [ ] 8.4 Abrir el PR hacia `devops` con pruebas en verde, indicando en la descripción las dependencias abiertas del grupo 9

## 9. Abiertas — dependen de Perfiles y permisos (módulo 2)

> Se cierran cuando el módulo 2 *Estudiantes y profesores* (rama `feature/estudiantes-profesores`) se integre en `devops` con el contrato descrito en `design.md` › Dependencias abiertas.

- [ ] 9.1 (DEP-EVT-01) Resolver la casa del jefe de casa con el contrato del módulo 2 y limitar a esa casa sus eventos, anuncios y lechuzas a grupo
- [ ] 9.2 (DEP-EVT-03) Añadir el alcance `estudiantes_profesor` a `Publico` y a `eventos_visibles` usando la relación profesor–estudiante
- [ ] 9.3 (DEP-EVT-03) Permitir al profesor crear eventos académicos, publicar anuncios y enviar lechuzas a sus estudiantes en los formularios y en `enviar_lechuza`
- [ ] 9.4 (DEP-EVT-02) Añadir el alcance `anio` a `Publico`, a `eventos_visibles` y al formulario de eventos
- [ ] 9.5 (DEP-EVT-01, DEP-EVT-03) Completar en la matriz de permisos (2.1) las reglas "su casa" del jefe de casa y "sus estudiantes" del profesor
- [ ] 9.6 (DEP-EVT-01, DEP-EVT-02, DEP-EVT-03) Pruebas: jefe de casa de Hufflepuff recibe 403 al dirigir a Ravenclaw; lechuza del jefe de casa solo llega a su casa; profesor publica y escribe a sus estudiantes y otros estudiantes no lo reciben; evento de un año solo lo ven los estudiantes de ese año
- [ ] 9.7 (DEP-EVT-01, DEP-EVT-02, DEP-EVT-03) Ampliar `seed_eventos` con jefe de casa, profesor con estudiantes y eventos por año
