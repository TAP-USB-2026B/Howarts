## Context

Ver `proposal.md` (Why) y las specs en `specs/eventos/*` para el comportamiento. Estado actual del código relevante:

- Hay una sola app Django, `Howarts_app`, con `models/` (un modelo por archivo, hoy solo `StudentProfile` con `user` y `house`), `controllers/` y `management/commands/seed_users.py`.
- Los roles son grupos de Django listados en `ROLE_DATA` (`Howarts_app/Howarts_app/views.py`); el dashboard toma el primer grupo del usuario que esté en `ROLE_DATA`.
- `templates/base.html` (AdminLTE 4) es el layout privado; `dashboard.html` recibe el contexto del rol.
- `settings.py`: `USE_TZ = True`, `TIME_ZONE = 'UTC'`, `LANGUAGE_CODE = 'en-us'`, SQLite en desarrollo (PostgreSQL llega desde `devops`).
- `Context/especificacion.md` §20 sugiere las apps `events`, `owl_post` y `notifications`.
- El módulo 2 aún no publica año académico ni relación profesor–estudiante.

## Goals / Non-Goals

**Goals:**
- Un modelo de público reutilizable por eventos y anuncios, resuelto en una sola consulta.
- Envíos masivos de lechuzas (todo el colegio) en operaciones de base de datos acotadas.
- Una sola fuente de verdad para los permisos del módulo.
- Un contrato de servicios estable para los módulos 1, 5, 6, 7, 8, 9 y 12 antes de crear migraciones.

**Non-Goals:**
- Cambiar `TIME_ZONE`, `LANGUAGE_CODE` u otra configuración global desde esta rama.
- Tareas asíncronas (Celery/Redis) para los envíos: el volumen esperado (~1.300 usuarios) se resuelve de forma síncrona.
- API REST pública; el contrato es una interfaz de servicios Python dentro del monolito.

## Decisions

### D1. Tres apps Django: `events`, `owl_post` y `notifications`
- `events`: eventos, ceremonias, momentos de ceremonia, público y anuncios (con su registro de lectura).
- `owl_post`: lechuzas, copias por destinatario y servicio de envío.
- `notifications`: context processor del contador de no leídas y bloques del dashboard (próximos eventos, anuncios vigentes).
- **Por qué**: sigue §20 de `especificacion.md` y permite que otros módulos dependan solo de `owl_post` (enviar lechuzas) o solo de `events` (crear eventos). **Alternativa**: una sola app `comunicaciones` — más simple, pero mezcla responsabilidades y contradice el plan de apps del proyecto. **Alternativa**: seguir metiendo todo en `Howarts_app/models/` — choca con la meta de monolito modular de `Context/modulos.md`.
- Dentro de cada app se respeta la convención del proyecto: un modelo por archivo en `models/`, controladores en `controllers/`, lógica en `services/`.

### D2. Modelo `Publico` reutilizable
- Entidad con `alcance` (`todo`, `rol`, `casa`, `anio`) y `valor` (nombre del grupo, clave de casa de `StudentProfile.HOUSES` o año). `Evento` y `Anuncio` tienen una relación N a N con `Publico`.
- La visibilidad se resuelve con un único `Q` combinado: `alcance='todo'` OR (`alcance='rol'` AND `valor IN grupos del usuario`) OR (`alcance='casa'` AND `valor = casa del usuario`) OR (`alcance='anio'` AND `valor = año del usuario`), con `distinct()`.
- "Los estudiantes de un profesor" se modela temporalmente como `alcance='rol', valor='estudiante'` restringido por el servicio de permisos; cuando el módulo 2 publique la relación profesor–estudiante se añade el alcance correspondiente sin cambiar las specs.
- **Alternativa**: campos booleanos/JSON en cada evento — duplica lógica entre eventos y anuncios y complica las consultas.

### D3. Ceremonia como extensión 1 a 1 de Evento
- `Ceremonia` (subtipo) en relación 1 a 1 con un `Evento` de tipo `ceremonia`; `MomentoCeremonia` (hora, título, descripción) N a 1 con `Ceremonia`, con `ordering = ['hora']`.
- **Por qué**: la ceremonia aparece en el calendario sin consultas especiales. **Alternativa**: herencia multitabla de Django — equivalente en BD pero menos explícita al consultar.

### D4. Una copia por destinatario (`EntregaLechuza`) creada con `bulk_create`
- `Lechuza` guarda remitente, asunto, mensaje, tipo, fecha, `es_automatica` y `respuesta_a`. `EntregaLechuza` guarda destinatario, `leida`, `fecha_lectura` y `archivada`, con `unique_together (lechuza, destinatario)` e índice por `(destinatario, leida, archivada)`.
- Para grupos se resuelven los IDs de usuario con una consulta y se insertan las copias con `bulk_create(batch_size=500)` dentro de `transaction.atomic()` (RNF-EVT-03).
- **Alternativa**: una sola fila por envío a grupo con una tabla de "leídos" — ahorra filas, pero complica bandejas, archivado y contador por usuario.

### D5. Servicio público de envío y contrato del módulo
- `owl_post/services/envio.py` expone `enviar_lechuza(remitente, destinatarios=None, grupo=None, tipo, asunto, mensaje, automatica=False)`; las vistas también lo usan, así las validaciones son idénticas para envíos manuales y automáticos.
- `events/services/consultas.py` expone `eventos_visibles(usuario, desde, hasta)` y `crear_evento(autor, ..., publico)`; `owl_post/services/contador.py` expone `contar_no_leidas(usuario)`.
- El contrato se documenta en el README de cada app. **Alternativa**: señales de Django — acoplan menos pero ocultan errores de validación al módulo llamador.

### D6. Permisos centralizados
- `events/permisos.py` contiene la matriz de §3 como un diccionario `rol → acciones/alcances` y funciones `puede(usuario, accion, publico=None)`; vistas y servicios la consultan y devuelven 403 mediante un decorador. Se reutilizan los grupos de `ROLE_DATA`; no se crean permisos de modelo nuevos.
- Lechuzas ajenas: los querysets parten siempre de `EntregaLechuza.objects.filter(destinatario=request.user)` o `Lechuza.objects.filter(remitente=request.user)`, por lo que un objeto ajeno da 404 (`get_object_or_404`).
- **Alternativa**: permisos de modelo de Django (`has_perm`) — no expresan reglas por casa o público.

### D7. Contador de no leídas vía context processor
- `notifications.context_processors.lechuzas_no_leidas` añade el número a todas las plantillas con un único `count()` sobre el índice de D4; `base.html` lo muestra en la barra superior.
- **Alternativa**: calcularlo en cada vista — se olvida en alguna vista y viola "una sola consulta".

### D8. Fechas y zona horaria
- Todos los `DateTimeField` se guardan con `USE_TZ = True` (ya activo). `settings.py` tiene `TIME_ZONE = 'UTC'`; mostrar la hora local del colegio exige cambiar esa configuración global, lo que se acuerda con `devops` y no se hace desde esta rama. Las plantillas usan los filtros de fecha de Django para que el cambio posterior no requiera tocar el módulo.

### D9. Supuestos para las preguntas abiertas de §9
- **Lechuzas familiares** — *Supuesto, validar con Orteqk*: se conserva el tipo "familiar" solo para mensajes del colegio dirigidos al estudiante sobre asuntos familiares; no se crean usuarios familia.
- **Estudiantes entre sí** — *Supuesto, validar con Orteqk*: los estudiantes pueden enviar lechuzas a cualquier persona, como indica la tabla de §3.
- **Moderación** — *Supuesto, validar con Orteqk*: no hay moderación, porque los estudiantes no publican anuncios.

## Risks / Trade-offs

- [Volumen de filas: ~1.300 copias por cada envío a todo el colegio] → índices en `EntregaLechuza`, `bulk_create` por lotes y paginación de bandejas.
- [Contrato usado por varios módulos antes de estabilizarse] → acordarlo en el PR de `devops` antes de las migraciones y no cambiar firmas sin avisar.
- [El módulo 2 aún no expone año académico ni relación profesor–estudiante] → el alcance `anio` existe pero no se ofrece en formularios hasta que haya datos; "sus estudiantes" se resuelve temporalmente como el rol `estudiante`.
- [Hora mostrada en UTC mientras `devops` no cambie `TIME_ZONE`] → documentarlo en el PR y usar filtros de fecha de Django.
- [Usuarios con varios grupos] → `puede()` concede la acción si cualquiera de sus grupos la permite, en lugar de usar solo el primer grupo como hace hoy el dashboard.

## Migration Plan

1. Crear las apps y registrarlas en `INSTALLED_APPS`; añadir el context processor.
2. Generar migraciones iniciales de `events` y `owl_post` (solo creación de tablas; no alteran tablas existentes).
3. Comando `seed_eventos` idempotente con eventos, una ceremonia de Selección, anuncios y lechuzas de ejemplo.
4. Integrar en `base.html` (contador) y `dashboard.html` (próximos eventos y anuncios vigentes) detrás de comprobaciones de existencia, para no romper otras ramas.
5. Rollback: revertir el PR y ejecutar `migrate events zero` y `migrate owl_post zero`; ninguna tabla previa se modifica.

## Open Questions

- Usuarios de GitHub de Jose y de Santiago (figura como "amigo jose" en el Excel) para asignar los PR.
- Actualizar `Context/modulos.md` con la asignación real del Excel (principal Jose, colaborador Santiago).
- Fecha en que el módulo 2 publicará año académico y relación profesor–estudiante, para activar esos alcances.
