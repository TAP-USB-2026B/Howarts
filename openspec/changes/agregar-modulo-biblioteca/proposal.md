# Propuesta: agregar-modulo-biblioteca

## Por qué

El sistema tiene el rol `bibliotecario` definido en ROLE_DATA con módulos "Catálogo de libros", "Préstamos" y "Sección restringida", pero estas páginas no existen. Los estudiantes también ven "Biblioteca" en su menú pero no hay nada detrás. Se necesita un módulo completo de gestión bibliotecaria que cumpla las reglas del mundo mágico (acceso restringido requiere autorización formal).

## Qué cambia

- **Nueva app `biblioteca`** con 6 entidades: `Material`, `Ejemplar`, `Prestamo`, `Reserva`, `Multa`, `AutorizacionRestringida`.
- **Catálogo consultable** por todos los usuarios autenticados, con búsqueda por título/autor/género.
- **Ciclo de préstamo-devolución** gestionado exclusivamente por el Bibliotecario.
- **Sistema de reservas** automático: al devolver un ejemplar con reserva activa, cambia de estado solo.
- **Multas automáticas** calculadas al momento de la devolución tardía.
- **Sección restringida** con flujo formal de solicitud → aprobación → préstamo.
- Sin cambios breaking en modelos existentes.

## Capacidades nuevas

- `catalogo` — catálogo de materiales y ejemplares
- `prestamos` — ciclo de préstamo y devolución
- `reservas` — reservas de ejemplares no disponibles
- `multas` — multas por retraso
- `seccion-restringida` — autorización y acceso a materiales restringidos
- `control-acceso` — RBAC por rol para el módulo

## Impacto

| Elemento | Cambio |
|---|---|
| App nueva | `biblioteca` |
| Entidades nuevas | `Material`, `Ejemplar`, `Prestamo`, `Reserva`, `Multa`, `AutorizacionRestringida` |
| BREAKING | Ninguno |
| Dependencias | Módulo 2 (perfiles de usuario para préstamos) |
| Integración con | Módulo 10 (lechuzas de notificación — opcional en MVP) |
