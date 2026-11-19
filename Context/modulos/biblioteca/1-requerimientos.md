# Módulo 6 — Requerimientos: Biblioteca y sección restringida

## Ficha

| Campo | Valor |
|---|---|
| App Django | `biblioteca` |
| Responsable (P) | AleSalTovar |
| Colaborador (C) | Im-Samuel |
| Fase | MVP (Fase 1) |
| Orden de integración | 5 |

---

## Requerimientos funcionales

### RF-BIB-01 — Catálogo de materiales
El sistema DEBE mantener un catálogo de materiales bibliográficos (libros, manuscritos, investigaciones) con título, autor(es), año, género, ISBN/código y número de ejemplares disponibles.

### RF-BIB-02 — Registrar préstamo
El Bibliotecario DEBE poder registrar el préstamo de un ejemplar disponible a un estudiante o profesor autenticado.

### RF-BIB-03 — Registrar devolución
El Bibliotecario DEBE poder registrar la devolución de un ejemplar prestado; el sistema actualiza automáticamente la disponibilidad.

### RF-BIB-04 — Reservar ejemplar
Cualquier usuario autenticado DEBE poder reservar un ejemplar no disponible; la reserva se activa automáticamente cuando el ejemplar es devuelto.

### RF-BIB-05 — Gestionar multas por retraso
El sistema DEBE calcular y registrar automáticamente multas por días de retraso al momento de la devolución.

### RF-BIB-06 — Ver historial de préstamos del usuario
Un usuario autenticado DEBE poder ver su propio historial de préstamos. El Bibliotecario DEBE poder ver el historial de cualquier usuario.

### RF-BIB-07 — Buscar en el catálogo
El sistema DEBE permitir buscar materiales por título, autor o género con resultados en tiempo real.

### RF-BIB-08 — Sección restringida: solicitar autorización
Un usuario autenticado (estudiante o prefecto) DEBE poder solicitar acceso a un material de la sección restringida. La autorización DEBE ser aprobada por un Profesor, Subdirector o Director.

### RF-BIB-09 — Sección restringida: registrar acceso autorizado
El Bibliotecario DEBE poder registrar el préstamo de un material de la sección restringida solo si existe una autorización aprobada vigente.

---

## Requerimientos no funcionales

### RNF-BIB-01 — Solo el Bibliotecario gestiona préstamos y devoluciones
La operación de registrar préstamo y devolución está reservada al rol `bibliotecario`. Otros roles solo pueden ver el catálogo o reservar.

### RNF-BIB-02 — Disponibilidad validada en servidor
Un ejemplar no puede prestarse si ya está en estado "prestado". La validación se hace en el servidor.

### RNF-BIB-03 — Multas calculadas automáticamente
Las multas se calculan en el momento de la devolución según los días de retraso respecto a la fecha de vencimiento, sin intervención manual.

### RNF-BIB-04 — Autorización escrita para sección restringida
El acceso a la sección restringida requiere una `AutorizacionRestringida` aprobada; el Bibliotecario NO PUEDE registrar ese préstamo sin ella.

### RNF-BIB-05 — Acceso solo con sesión iniciada
Todas las páginas del módulo requieren sesión activa; un anónimo es redirigido al login.

### RNF-BIB-06 — Trazabilidad de operaciones
Toda operación de préstamo, devolución, reserva y multa guarda al usuario responsable, la fecha y el estado resultante.

---

## Modelo de datos propuesto

```
Material
  titulo          CharField
  autores         CharField
  anio            IntegerField
  genero          CharField
  isbn            CharField(blank=True)
  restringido     BooleanField(default=False)

Ejemplar
  material        ForeignKey(Material)
  codigo          CharField (único)
  estado          CharField(choices=['disponible','prestado','reservado','vencido'])

Prestamo
  ejemplar        ForeignKey(Ejemplar)
  usuario         ForeignKey(User)
  fecha_prestamo  DateTimeField(auto_now_add=True)
  fecha_vencimiento DateField
  fecha_devolucion  DateField(null=True, blank=True)
  registrado_por  ForeignKey(User, related_name='prestamos_registrados')
  autorizacion    ForeignKey('AutorizacionRestringida', null=True, blank=True)

Reserva
  ejemplar        ForeignKey(Ejemplar)
  usuario         ForeignKey(User)
  fecha_reserva   DateTimeField(auto_now_add=True)
  activa          BooleanField(default=True)

Multa
  prestamo        OneToOneField(Prestamo)
  dias_retraso    IntegerField
  monto           DecimalField(max_digits=6, decimal_places=2)
  pagada          BooleanField(default=False)
  fecha_generada  DateTimeField(auto_now_add=True)

AutorizacionRestringida
  material        ForeignKey(Material)
  solicitante     ForeignKey(User)
  autorizado_por  ForeignKey(User, null=True, blank=True)
  estado          CharField(choices=['pendiente','aprobada','rechazada'])
  fecha_solicitud DateTimeField(auto_now_add=True)
  fecha_resolucion DateTimeField(null=True, blank=True)
```

---

## Dependencias

| Módulo | Tipo | Razón |
|---|---|---|
| Módulo 2 — Estudiantes | Requerida | Perfil del usuario para préstamos y permisos |

---

## Preguntas abiertas

1. ¿Las multas se pagan en el sistema o solo se registran?
2. ¿Un usuario con multa activa puede pedir nuevos préstamos?
3. ¿Cuántos días de préstamo aplican por defecto?
4. ¿Los profesores también pueden pedir autorización a la sección restringida?
