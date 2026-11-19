# Diseño: agregar-modulo-biblioteca

## D1 — Nueva app `biblioteca`

App independiente, registrada en `INSTALLED_APPS`. No toca `Howarts_app` ni `perfiles`.

## D2 — `Ejemplar` como entidad de disponibilidad

La disponibilidad no se calcula; se almacena en `Ejemplar.estado`. Los estados posibles son: `disponible`, `prestado`, `reservado`, `vencido`. Las transiciones se hacen solo desde los servicios, nunca directamente desde las vistas.

```
disponible → prestado  (al registrar préstamo)
prestado   → disponible (al devolver sin reservas)
prestado   → reservado  (al devolver con reserva activa)
disponible → reservado  (al activar reserva)
cualquiera → vencido    (tarea periódica — fuera del MVP)
```

## D3 — Multas calculadas al momento de devolución

Las multas NO se calculan con una tarea Celery periódica (fuera del MVP). Se calculan en `services/prestamos.py::devolver(prestamo)` al registrar la devolución:

```python
dias = (fecha_devolucion - prestamo.fecha_vencimiento).days
if dias > 0:
    Multa.objects.create(prestamo=prestamo, dias_retraso=dias, monto=dias * MULTA_POR_DIA)
```

`MULTA_POR_DIA` se define como constante en `biblioteca/constants.py`.

## D4 — Reservas como cola FIFO

Al devolver un ejemplar con reservas activas, se activa la reserva más antigua (`order_by('fecha_reserva').first()`). Las demás siguen en espera.

## D5 — Sección restringida: flujo de autorización

```
Estudiante solicita → AutorizacionRestringida(estado='pendiente')
Profesor/Director aprueba → estado='aprobada'
Bibliotecario registra préstamo → verifica autorización aprobada vigente
```

Una autorización es "vigente" si fue aprobada en los últimos 30 días (configurable). `services/restringida.py::verificar_autorizacion(usuario, material)` es la única función que valida esto.

## D6 — Servicio `services/prestamos.py`

```python
def prestar(bibliotecario, ejemplar, usuario, autorizacion=None) -> Prestamo
def devolver(prestamo) -> Multa | None
def reservar(usuario, ejemplar) -> Reserva
def cancelar_reserva(reserva) -> None
```

Ninguna vista llama directamente a `Ejemplar.estado =`; todo pasa por los servicios.

## D7 — Búsqueda con ORM

`Q(titulo__icontains=…) | Q(autores__icontains=…) | Q(genero__icontains=…)` con HTMX para resultados en tiempo real, sin librerías externas.

## D8 — Sin integración de pago en MVP

Las multas se registran y el Bibliotecario las marca como pagadas manualmente. No hay pasarela de pago.

## Dependencias abiertas

| ID | Descripción | Módulo origen |
|---|---|---|
| DEP-BIB-01 | Casa del Jefe de Casa para filtros de sección restringida | Módulo 2 — Estudiantes y profesores |

## Riesgos

| Riesgo | Mitigación |
|---|---|
| Estado de ejemplar inconsistente si dos operaciones concurren | Usar `select_for_update()` en `prestar()` |
| Autorización vencida usada para préstamo | `verificar_autorizacion` comprueba fecha de aprobación |

## Plan de migración

1. Crear app `biblioteca` y registrarla.
2. `makemigrations biblioteca` → `0001_initial.py`.
3. `migrate` y verificar con datos de ejemplo.
4. Crear comando `seed_biblioteca.py` con materiales de prueba del mundo mágico.
