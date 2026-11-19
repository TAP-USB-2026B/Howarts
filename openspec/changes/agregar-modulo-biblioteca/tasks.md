# Tareas: agregar-modulo-biblioteca

## Grupo 1 — Estructura de la app

- [ ] 1.1 Crear app `biblioteca` con `python manage.py startapp biblioteca`
- [ ] 1.2 Registrar `biblioteca` en `INSTALLED_APPS`
- [ ] 1.3 Crear carpeta `biblioteca/services/` con `__init__.py`, `prestamos.py` y `restringida.py`
- [ ] 1.4 Crear `biblioteca/constants.py` con `MULTA_POR_DIA` y `DIAS_VIGENCIA_AUTORIZACION`

## Grupo 2 — Modelos y migraciones

- [ ] 2.1 Crear modelo `Material` (titulo, autores, anio, genero, isbn, restringido)
- [ ] 2.2 Crear modelo `Ejemplar` (material, codigo, estado) con choices y `select_for_update` en servicio
- [ ] 2.3 Crear modelo `Prestamo` (ejemplar, usuario, fechas, registrado_por, autorizacion)
- [ ] 2.4 Crear modelo `Reserva` (ejemplar, usuario, fecha_reserva, activa)
- [ ] 2.5 Crear modelo `Multa` (prestamo OneToOne, dias_retraso, monto, pagada, fecha_generada)
- [ ] 2.6 Crear modelo `AutorizacionRestringida` (material, solicitante, autorizado_por, estado, fechas)
- [ ] 2.7 Correr `makemigrations biblioteca` y `migrate`
- [ ] 2.8 Registrar todos los modelos en `biblioteca/admin.py`

## Grupo 3 — Servicios

- [ ] 3.1 Implementar `prestar(bibliotecario, ejemplar, usuario, autorizacion=None)` en `services/prestamos.py`
- [ ] 3.2 Implementar `devolver(prestamo)` con cálculo de multa y activación de reserva
- [ ] 3.3 Implementar `reservar(usuario, ejemplar)` y `cancelar_reserva(reserva)`
- [ ] 3.4 Implementar `verificar_autorizacion(usuario, material)` en `services/restringida.py`

## Grupo 4 — Catálogo (vistas y URLs)

- [ ] 4.1 Vista `catalogo` (GET: listado con búsqueda HTMX)
- [ ] 4.2 Vista `material_detalle` (GET: ver material con ejemplares y disponibilidad)
- [ ] 4.3 Vista `material_crear` y `material_editar` (POST: solo Bibliotecario)
- [ ] 4.4 Vista `ejemplar_crear` (POST: agregar ejemplar a un material, solo Bibliotecario)

## Grupo 5 — Préstamos y devoluciones

- [ ] 5.1 Vista `prestamo_registrar` (POST: solo Bibliotecario, usa servicio `prestar`)
- [ ] 5.2 Vista `devolucion_registrar` (POST: solo Bibliotecario, usa servicio `devolver`)
- [ ] 5.3 Vista `mis_prestamos` (GET: historial del usuario actual)
- [ ] 5.4 Vista `prestamos_lista` (GET: todos los préstamos activos, solo Bibliotecario)

## Grupo 6 — Reservas

- [ ] 6.1 Vista `reservar_ejemplar` (POST: cualquier usuario autenticado)
- [ ] 6.2 Vista `cancelar_reserva` (POST: el propio usuario)
- [ ] 6.3 Vista `mis_reservas` (GET: reservas activas del usuario)

## Grupo 7 — Multas

- [ ] 7.1 Vista `mis_multas` (GET: multas del usuario actual)
- [ ] 7.2 Vista `multa_pagar` (POST: Bibliotecario marca multa como pagada)
- [ ] 7.3 Vista `multas_lista` (GET: todas las multas, solo Bibliotecario)

## Grupo 8 — Sección restringida

- [ ] 8.1 Vista `solicitar_acceso_restringido` (POST: estudiante/prefecto)
- [ ] 8.2 Vista `solicitudes_pendientes` (GET: Profesor/Subdirector/Director)
- [ ] 8.3 Vista `resolver_solicitud` (POST: aprobar o rechazar)

## Grupo 9 — Plantillas

- [ ] 9.1 `biblioteca/catalogo.html`
- [ ] 9.2 `biblioteca/material_detalle.html`
- [ ] 9.3 `biblioteca/mis_prestamos.html`
- [ ] 9.4 `biblioteca/mis_multas.html`
- [ ] 9.5 `biblioteca/solicitudes_restringidas.html`

## Grupo 10 — Tests

- [ ] 10.1 Test: préstamo de ejemplar disponible → estado cambia a "prestado"
- [ ] 10.2 Test: préstamo de ejemplar ya prestado → rechazado
- [ ] 10.3 Test: devolución tardía → multa generada automáticamente
- [ ] 10.4 Test: devolución con reserva activa → ejemplar cambia a "reservado"
- [ ] 10.5 Test: préstamo de material restringido sin autorización → rechazado
- [ ] 10.6 Test: solo el Bibliotecario puede registrar préstamos (otros → 403)

## Grupo 11 — Datos de ejemplo y documentación

- [ ] 11.1 Comando `seed_biblioteca.py`: materiales del mundo mágico (Hechizos Avanzados, Historia de la Magia, etc.)
- [ ] 11.2 Incluir materiales de sección restringida (Artes Oscuras, Pociones Prohibidas)
- [ ] 11.3 Actualizar `Context/modulos/biblioteca/README.md` con instrucciones de instalación
