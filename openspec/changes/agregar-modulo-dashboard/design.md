# Diseño: agregar-modulo-dashboard

## D1 — Nueva app `dashboard` de solo lectura

App independiente registrada en `INSTALLED_APPS`. No define modelos ni migraciones: consulta los modelos de otros módulos. Esto evita conflictos de migraciones con las demás ramas.

```
dashboard/
├── apps.py
├── urls.py
├── views.py              ← vistas delgadas: validan acceso y llaman servicios
├── roles.py              ← obtener_rol(user) y mapa ROL → widgets
├── filtros.py            ← FiltroForm (desde, hasta, casa) y alcance por rol
├── contexto.py           ← dataclass ContextoDashboard
├── tipos.py              ← dataclasses Indicador, Grafica y Reporte
├── casas.py              ← casas y colores oficiales
├── providers/
│   ├── __init__.py       ← registro de proveedores
│   ├── base.py           ← clase Proveedor
│   ├── utilidades.py     ← series mensuales
│   ├── estudiantes.py    ← disponible desde ya (StudentProfile)
│   ├── biblioteca.py     ← Módulo 6 (modelos ya especificados)
│   └── pendientes.py     ← puntos, académico, Quidditch, eventos, conserjería, enfermería
│                            (responden "Sin datos" hasta que su módulo se integre)
├── services/
│   ├── panel.py          ← construir_panel(contexto) -> dict para la plantilla
│   └── reportes.py       ← generar_csv(reporte, contexto) -> HttpResponse
├── templates/dashboard/  ← panel.html (base funcional; diseño final: dmunevar18-ops)
├── static/dashboard/     ← panel.css y charts.js
└── tests/
```

## D2 — Patrón Proveedor (Strategy + Registry)

Cada módulo de origen tiene un proveedor con la misma interfaz:

```python
class Proveedor:
    clave: str            # 'biblioteca'
    app_label: str        # app Django de la que depende

    def disponible(self) -> bool:
        return apps.is_installed(self.app_label)

    def indicadores(self, ctx: ContextoDashboard) -> dict[str, Indicador]: ...
    def graficas(self, ctx: ContextoDashboard) -> dict[str, Grafica]: ...
    def reportes(self) -> dict[str, Reporte]: ...
```

- Si `disponible()` es falso, el panel muestra el indicador con `valor=None` y la plantilla imprime "Sin datos".
- Los modelos se obtienen con `apps.get_model('biblioteca', 'Prestamo')` **dentro** del método, nunca al importar el archivo (RNF-DASH-04).
- Cuando un módulo se integre a `devops`, solo se ajusta su proveedor; el resto no cambia.

## D3 — Mapa de widgets por rol

`roles.py` declara qué ve cada rol, usando claves `"proveedor.indicador"`:

```python
WIDGETS_POR_ROL = {
    'director': {
        'indicadores': ['estudiantes.total', 'estudiantes.por_casa', 'puntos.clasificacion',
                        'biblioteca.prestamos_activos', 'biblioteca.prestamos_vencidos',
                        'eventos.del_periodo', 'eventos.mensajes_sin_leer', 'enfermeria.atenciones'],
        'graficas': ['puntos.por_casa', 'estudiantes.por_casa', 'biblioteca.prestamos_por_mes'],
        'reportes': ['estudiantes.por_casa', 'puntos.copa', 'biblioteca.prestamos', 'biblioteca.restringida'],
    },
    ...
}
```

`obtener_rol(user)` usa la misma regla que hoy (`ROLE_DATA` + grupos del usuario), importando `ROLE_DATA` de `Howarts_app.views` sin modificarlo (RNF-DASH-07).

## D4 — Contexto del dashboard

```python
@dataclass(frozen=True)
class ContextoDashboard:
    usuario: User
    rol: str
    casa: str | None        # None = todas
    desde: date
    hasta: date
    casa_fija: bool         # True para jefe_casa, prefecto y estudiante
```

Todos los proveedores reciben el mismo contexto, así los filtros se aplican igual en todos lados.

## D5 — Alcance de casa forzado en servidor

- `estudiante` y `prefecto`: casa = `user.student_profile.house`.
- `jefe_casa`: casa del Jefe de Casa (DEP-DASH-02). Mientras el Módulo 2 no la exponga, el panel del Jefe de Casa muestra los indicadores por casa como "Sin datos".
- Si un usuario con `casa_fija=True` envía `?casa=otra`, el parámetro se ignora (RNF-DASH-02).

## D6 — Gráficas por JSON

`GET /dashboard/api/graficas/<proveedor>/<grafica>/?desde=&hasta=&casa=` devuelve:

```json
{"tipo": "bar", "titulo": "Puntos por casa",
 "labels": ["Gryffindor", "Hufflepuff", "Ravenclaw", "Slytherin"],
 "datasets": [{"label": "Puntos", "data": [482, 421, 455, 398],
               "backgroundColor": ["#740001", "#FFDB00", "#0E1A40", "#1A472A"]}],
 "sin_datos": false}
```

El formato coincide con la configuración de Chart.js para que el frontend la use directamente. Si la gráfica no está en el mapa del rol → 403. Chart.js se carga por CDN en `{% block extra_js %}`.

## D7 — Reportes CSV

`GET /dashboard/reportes/<proveedor>/<reporte>.csv` con los mismos filtros. Se genera con el módulo `csv` de la librería estándar, en UTF-8 con BOM y separador `;` para que Excel en español lo abra bien. Nombre de archivo: `<reporte>_<desde>_<hasta>.csv`.

## D8 — Rendimiento

Cada indicador usa una consulta agregada (`count`, `annotate(Count)`, `aggregate(Sum)`). Las pruebas verifican el número de consultas con `assertNumQueries`.

## D9 — Integración con el proyecto

1. `INSTALLED_APPS += ['dashboard']`.
2. En `Howarts_app/urls.py`, `path('dashboard/', include('dashboard.urls'))` y la vista principal conserva `name='dashboard'`.
3. Se elimina la vista `dashboard` y `standings` de `Howarts_app/views.py`.
4. `templates/dashboard.html` pasa a extender las plantillas por rol de `dashboard/templates/dashboard/`.

## Dependencias abiertas

Ver DEP-DASH-01..07 en `Context/modulos/dashboard/README.md`.

## Riesgos

| Riesgo | Mitigación |
|---|---|
| Un módulo cambia nombres de modelos o campos | Cada proveedor está aislado; las pruebas del proveedor fallan y se corrige un solo archivo |
| Fuga de datos de otra casa o de otro usuario | Alcance forzado en `ContextoDashboard` y pruebas por rol |
| Exposición de datos médicos | Proveedor de enfermería solo devuelve totales y solo para `enfermero`/`director` |
| Conflicto al modificar `views.py`/`urls.py` compartidos | Cambios mínimos y al final; rama actualizada con `devops` antes del PR |

## Plan de migración

No hay migraciones (la app no tiene modelos). Solo registrar la app y cambiar la ruta.
