# Tareas: agregar-modulo-dashboard

> Estado 2026-11-19: backend listo y probado (27 pruebas). Las plantillas y `charts.js` entregados son una **base funcional**; el diseño final (grupos 5 y 6) sigue a cargo del frontend.

Responsable de cada grupo: **B** = backend (cpvpiedrahita-sudo), **F** = frontend (dmunevar18-ops).

## Grupo 1 — Estructura de la app (B)

- [x] 1.1 Crear app `dashboard` con `python manage.py startapp dashboard`
- [x] 1.2 Registrar `dashboard` en `INSTALLED_APPS`
- [x] 1.3 Crear `tipos.py` con dataclasses `Indicador` y `Grafica`
- [x] 1.4 Crear `contexto.py` con dataclass `ContextoDashboard`
- [x] 1.5 Crear `roles.py` con `obtener_rol(user)` (reutiliza `ROLE_DATA`) y `WIDGETS_POR_ROL`

## Grupo 2 — Proveedores (B)

- [x] 2.1 Crear `providers/base.py` con la clase `Proveedor` (`disponible`, `indicadores`, `graficas`, `reportes`)
- [x] 2.2 Crear `providers/__init__.py` con el registro de proveedores
- [x] 2.3 Implementar `providers/estudiantes.py` (total, por casa, usuarios por rol) — disponible desde ya
- [x] 2.4 Implementar `providers/biblioteca.py` contra los modelos especificados en `agregar-modulo-biblioteca` (préstamos activos/vencidos, reservas, multas, préstamos por mes)
- [ ] 2.5 Implementar el proveedor de puntos (hoy en `providers/pendientes.py`) (clasificación de la Copa) — completar cuando el Módulo 5 publique su modelo
- [x] 2.6 Crear (en `providers/pendientes.py`) proveedores `academico`, `quidditch`, `eventos`, `conserjeria`, `enfermeria` que respondan "Sin datos" hasta que su módulo se integre

## Grupo 3 — Filtros y servicios (B)

- [x] 3.1 Crear `filtros.py` con `FiltroForm` (desde, hasta, casa) y validaciones
- [x] 3.2 Aplicar casa fija para `estudiante`, `prefecto` y `jefe_casa`
- [x] 3.3 Crear `services/panel.py::construir_panel(contexto)`
- [x] 3.4 Crear `services/reportes.py::generar_csv(proveedor, reporte, contexto)` (UTF-8 con BOM, `;`)

## Grupo 4 — Vistas y URLs (B)

- [x] 4.1 Vista `panel` (GET `/dashboard/`, `name='dashboard'`)
- [x] 4.2 Vista `grafica_json` (GET `/dashboard/api/graficas/<proveedor>/<grafica>/`)
- [x] 4.3 Vista `reporte_csv` (GET `/dashboard/reportes/<proveedor>/<reporte>.csv`)
- [x] 4.4 Conectar `dashboard.urls` en `Howarts_app/urls.py` y retirar la vista `dashboard` y `standings` de `Howarts_app/views.py`

## Grupo 5 — Plantillas (F)

- [ ] 5.1 `dashboard/panel.html` (extiende `base.html`): encabezado, filtros, tarjetas, gráficas, accesos a módulos
- [ ] 5.2 Componente de tarjeta de indicador con estado "Sin datos"
- [ ] 5.3 Formulario de filtros (desde, hasta, casa; casa oculta para roles con casa fija)
- [ ] 5.4 Botones de descarga de reportes del rol
- [ ] 5.5 Corregir el contraste de los enlaces de las tarjetas de módulos y el encabezado de la Copa en `dashboard.css`

## Grupo 6 — Gráficas (F)

- [x] 6.1 Cargar Chart.js por CDN en `{% block extra_js %}`
- [x] 6.2 `static/js/dashboard-charts.js`: leer cada `<canvas data-url="…">`, pedir el JSON y dibujar la gráfica
- [x] 6.3 Mostrar mensaje cuando `sin_datos` es verdadero
- [ ] 6.4 Resaltar la casa del usuario en las gráficas de casas

## Grupo 7 — Pruebas (B)

- [x] 7.1 Test: anónimo es redirigido al login en panel, gráficas y reportes
- [x] 7.2 Test: cada rol ve solo los widgets de su mapa
- [x] 7.3 Test: "Estudiantes activos" y "por casa" coinciden con la base de datos
- [x] 7.4 Test: la plantilla no contiene cifras fijas (1,248 / 86 / 24 / 482 / 455 / 421 / 398)
- [x] 7.5 Test: proveedor de módulo no instalado devuelve "Sin datos" y el panel responde 200
- [x] 7.6 Test: estudiante con `?casa=otra` sigue viendo su casa
- [x] 7.7 Test: gráfica o reporte fuera del rol → 403; inexistente → 404
- [x] 7.8 Test: CSV con BOM, separador `;` y filtros aplicados
- [x] 7.9 Test: Subdirector no ve enfermería
- [x] 7.10 Test: panel del Director con `assertNumQueries` < 25

## Grupo 8 — Documentación (B + F)

- [x] 8.1 Actualizar `Context/modulos/dashboard/README.md` con instrucciones para probar el módulo
- [x] 8.2 Documentar en el README cómo otro módulo completa su proveedor al integrarse
- [ ] 8.3 Actualizar `Context/modulos.md` si cambian responsables o dependencias
