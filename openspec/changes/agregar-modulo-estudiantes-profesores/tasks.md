# Tareas: agregar-modulo-estudiantes-profesores

## Grupo 1 — Estructura de la app

- [ ] 1.1 Crear app `perfiles` con `python manage.py startapp perfiles`
- [ ] 1.2 Registrar `perfiles` en `INSTALLED_APPS` (settings.py)
- [ ] 1.3 Crear carpeta `perfiles/services/` con `__init__.py` y `permisos.py`

## Grupo 2 — Modelos y migraciones

- [ ] 2.1 Agregar campos `year`, `status`, `wand`, `pet` a `StudentProfile` (migración `0004_studentprofile_extend.py`)
- [ ] 2.2 Crear modelo `TeacherProfile` (user, house, status, created_at)
- [ ] 2.3 Crear modelo `JefeDeCasaAssignment` (user, house, active, assigned_at, assigned_by) con `UniqueConstraint`
- [ ] 2.4 Crear modelo `ProfileEditLog` (content_type, object_id, changed_by, changed_at, fields_changed)
- [ ] 2.5 Correr `makemigrations perfiles` y verificar que no rompe datos existentes
- [ ] 2.6 Correr `migrate` en entorno local y confirmar que `0003_...` sigue funcionando
- [ ] 2.7 Registrar todos los modelos en `perfiles/admin.py`

## Grupo 3 — Servicio de permisos

- [ ] 3.1 Implementar `casa_de_jefe(usuario)` en `services/permisos.py`
- [ ] 3.2 Implementar `puede_editar_estudiante(editor, estudiante_user)`
- [ ] 3.3 Implementar `puede_editar_profesor(editor)`
- [ ] 3.4 Implementar `es_rol(usuario, *roles)`

## Grupo 4 — Perfil de estudiante (vistas y URLs)

- [ ] 4.1 Vista `perfil_estudiante_detalle` (GET: ver perfil propio y ajeno con permisos)
- [ ] 4.2 Vista `perfil_estudiante_editar` (POST: editar con validaciones y log)
- [ ] 4.3 Vista `lista_estudiantes` (GET: listar con filtros casa/año/estado)
- [ ] 4.4 Registrar URLs en `perfiles/urls.py` y conectar a `Howarts_app/urls.py`

## Grupo 5 — Perfil de profesor (vistas y URLs)

- [ ] 5.1 Vista `perfil_profesor_detalle` (GET)
- [ ] 5.2 Vista `perfil_profesor_editar` (POST: solo director/subdirector o propio)
- [ ] 5.3 Vista `lista_profesores` (GET: filtros casa/estado)

## Grupo 6 — Jefe de casa (vistas y URLs)

- [ ] 6.1 Vista `asignar_jefe_casa` (POST: solo Director, desactiva anterior y activa nuevo)
- [ ] 6.2 Vista `mi_casa` (GET: jefe ve su casa y estudiantes asignados)
- [ ] 6.3 Vista `lista_jefes_casa` (GET: las cuatro casas con su jefe activo)

## Grupo 7 — Búsqueda y filtros

- [ ] 7.1 Vista `buscar_usuarios` (GET: búsqueda por nombre/username con filtro de rol)
- [ ] 7.2 Componente HTMX de autocompletar en el campo de búsqueda

## Grupo 8 — Plantillas

- [ ] 8.1 Plantilla `perfiles/estudiante_detalle.html`
- [ ] 8.2 Plantilla `perfiles/estudiante_lista.html`
- [ ] 8.3 Plantilla `perfiles/profesor_detalle.html`
- [ ] 8.4 Plantilla `perfiles/profesor_lista.html`
- [ ] 8.5 Plantilla `perfiles/mi_casa.html`
- [ ] 8.6 Plantilla `perfiles/jefes_casa.html`

## Grupo 9 — Tests

- [ ] 9.1 Test: estudiante ve su propio perfil
- [ ] 9.2 Test: jefe de casa no puede editar estudiante de otra casa (espera 403)
- [ ] 9.3 Test: director puede editar cualquier perfil
- [ ] 9.4 Test: asignación de jefe de casa desactiva el anterior
- [ ] 9.5 Test: `ProfileEditLog` se crea en cada edición
- [ ] 9.6 Test: migración `0004_...` no rompe datos de `0003_...`

## Grupo 10 — Datos de ejemplo y documentación

- [ ] 10.1 Comando `seed_perfiles.py`: crea TeacherProfile para cada usuario del grupo `profesor`, JefeDeCasaAssignment para cada casa
- [ ] 10.2 Actualizar `Context/usuarios.md` con los datos de ejemplo del módulo
- [ ] 10.3 Actualizar `Context/modulos/estudiantes-profesores/README.md` con instrucciones de instalación

## Grupo 11 — ABIERTO (depende de Módulo 3)

- [ ] 11.1 (DEP-ESP-01) Vista de materias del profesor en su perfil (requiere Módulo 3)
