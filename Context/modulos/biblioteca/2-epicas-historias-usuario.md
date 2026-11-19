# Módulo 6 — Épicas e historias de usuario: Biblioteca y sección restringida

## EP-BIB-01 — Catálogo y ejemplares

**Descripción:** Gestión del catálogo de materiales y sus ejemplares físicos.

### HU-BIB-01.1 — Consultar el catálogo (cualquier usuario autenticado)
> Como **usuario autenticado** quiero buscar materiales en el catálogo por título, autor o género para saber si el libro que necesito está disponible.

**Criterios de aceptación:**
- El buscador devuelve resultados al escribir al menos 2 caracteres.
- Cada resultado muestra título, autor, género, número de ejemplares disponibles y si es de la sección restringida.

### HU-BIB-01.2 — Gestionar catálogo (Bibliotecario)
> Como **Bibliotecario** quiero agregar, editar y dar de baja materiales del catálogo para mantenerlo actualizado.

**Criterios de aceptación:**
- Puedo crear materiales con todos sus campos.
- Puedo registrar ejemplares nuevos para un material existente.
- No puedo eliminar un material que tiene ejemplares con préstamos activos.

---

## EP-BIB-02 — Préstamos y devoluciones

**Descripción:** Ciclo completo de préstamo y devolución de un ejemplar.

### HU-BIB-02.1 — Registrar préstamo (Bibliotecario)
> Como **Bibliotecario** quiero registrar el préstamo de un ejemplar a un usuario para llevar el control de los materiales en circulación.

**Criterios de aceptación:**
- El sistema verifica que el ejemplar esté disponible antes de prestarlo.
- Se genera una fecha de vencimiento automática.
- Si el material es de la sección restringida, el sistema verifica que exista una autorización aprobada.

### HU-BIB-02.2 — Registrar devolución (Bibliotecario)
> Como **Bibliotecario** quiero registrar la devolución de un ejemplar para que quede disponible nuevamente.

**Criterios de aceptación:**
- Al registrar la devolución el ejemplar cambia a "disponible".
- Si hay una reserva activa para ese ejemplar, cambia a "reservado" automáticamente.
- Si hay retraso, se genera una multa automáticamente.

### HU-BIB-02.3 — Ver mi historial de préstamos (usuario)
> Como **usuario autenticado** quiero ver mi historial de préstamos (activos y pasados) para saber qué tengo prestado y qué devolví.

**Criterios de aceptación:**
- Veo préstamos activos con fecha de vencimiento.
- Veo préstamos devueltos con fecha de devolución.
- Si tengo una multa pendiente, aparece resaltada.

---

## EP-BIB-03 — Reservas

**Descripción:** Permitir a los usuarios reservar un ejemplar no disponible.

### HU-BIB-03.1 — Reservar ejemplar
> Como **usuario autenticado** quiero reservar un ejemplar que está prestado para ser el próximo en recibirlo cuando sea devuelto.

**Criterios de aceptación:**
- Solo puedo reservar si el ejemplar está en estado "prestado".
- Al devolver el ejemplar, el sistema me notifica (o cambia el estado a "reservado" automáticamente).

### HU-BIB-03.2 — Cancelar reserva
> Como **usuario autenticado** quiero cancelar mi reserva si ya no la necesito.

**Criterios de aceptación:**
- Puedo cancelar mi reserva activa.
- Al cancelarla, el siguiente en la lista de reservas (si lo hay) queda activo.

---

## EP-BIB-04 — Multas

**Descripción:** Generación y seguimiento de multas por devolución tardía.

### HU-BIB-04.1 — Ver y pagar mi multa (usuario)
> Como **usuario autenticado** quiero ver mis multas pendientes para saber qué debo y poder pagarlas.

**Criterios de aceptación:**
- Veo mis multas con días de retraso y monto.
- El Bibliotecario puede marcar una multa como pagada.

---

## EP-BIB-05 — Sección restringida

**Descripción:** Gestión de acceso a materiales que requieren autorización especial.

### HU-BIB-05.1 — Solicitar acceso a material restringido
> Como **estudiante o prefecto** quiero solicitar autorización para acceder a un material de la sección restringida para usarlo en un proyecto académico con justificación.

**Criterios de aceptación:**
- Puedo enviar una solicitud con justificación de texto.
- La solicitud queda en estado "pendiente" hasta que un Profesor, Subdirector o Director la apruebe o rechace.

### HU-BIB-05.2 — Aprobar o rechazar solicitud de acceso restringido (Profesor/Director)
> Como **Profesor, Subdirector o Director** quiero revisar solicitudes de acceso a la sección restringida para aprobarlas o rechazarlas.

**Criterios de aceptación:**
- Veo la lista de solicitudes pendientes con el nombre del solicitante y la justificación.
- Puedo aprobar o rechazar con un comentario opcional.
- El Bibliotecario puede registrar el préstamo solo si la autorización está aprobada.
