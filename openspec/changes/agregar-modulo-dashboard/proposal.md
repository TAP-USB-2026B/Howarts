# Propuesta: agregar-modulo-dashboard

## Por qué

El dashboard actual (`Howarts_app/views.py::dashboard` + `templates/dashboard.html`) muestra cifras fijas (1,248 estudiantes, 86 eventos, 24 mensajes) y una Copa de las Casas quemada en el código. Todos los roles ven las mismas tarjetas. El plan de módulos exige "datos calculados desde módulos reales, filtros por periodo/casa y ausencia de datos ficticios en producción". Se necesita un módulo que consolide la información de los demás módulos según el rol del usuario. (RF-DASH-01..10; EP-DASH-01..05)

## Qué cambia

- **Nueva app `dashboard`** sin modelos propios: solo lee datos de los otros módulos.
- **Proveedores de indicadores** por módulo de origen (estudiantes, puntos, biblioteca, académico, Quidditch, eventos, conserjería, enfermería). Cada proveedor detecta si su módulo está instalado; si no, responde "Sin datos". (RF-DASH-02, RF-DASH-03, RNF-DASH-04)
- **Panel por rol**: un mapa declarativo decide qué indicadores y gráficas ve cada rol. (RF-DASH-01)
- **Endpoints JSON** para las gráficas Chart.js. (RF-DASH-06)
- **Filtros** por periodo y casa, con el alcance de casa forzado según el rol. (RF-DASH-07, RF-DASH-08)
- **Reportes CSV** con los filtros activos. (RF-DASH-09)
- **Eliminación** de las cifras fijas de `dashboard.html` y de `standings` en `views.py`.

## Capacidades nuevas

- `panel-por-rol` — qué ve cada rol en su panel
- `indicadores` — cálculo de indicadores desde datos persistidos
- `graficas` — endpoints JSON y gráficas Chart.js
- `filtros` — periodo y casa
- `reportes` — exportación CSV
- `control-acceso` — sesión obligatoria y alcance por rol

## Impacto

| Elemento | Cambio |
|---|---|
| App nueva | `dashboard` |
| Entidades nuevas | Ninguna (módulo de solo lectura) |
| Archivos compartidos | `settings.py` (+1 línea en `INSTALLED_APPS`), `urls.py` (la ruta `dashboard/` apunta a la nueva vista, con el mismo `name`), `views.py` (se retira la vista `dashboard` y `standings`), `templates/dashboard.html` |
| BREAKING | Ninguno: el nombre de URL `dashboard` y el login se conservan |
| Dependencias | Módulos 2, 3, 5, 6, 7 y 10 (DEP-DASH-01..07); el módulo funciona sin ellos mostrando "Sin datos" |
