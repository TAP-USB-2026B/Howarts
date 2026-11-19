# Tareas — Portal público y casas

Tareas derivadas de los issues [`ISS-PC-01` a `ISS-PC-05`](../../../portal-publico-casas/portal-publico-casas/3-issues.md). Cada grupo corresponde a un issue; el orden de ejecución respeta las dependencias entre navegación, contenido, casas, interfaz y verificación.

## 1. ISS-PC-01 — Estructura de rutas y navegación del portal

- [ ] T-01.1 Revisar `urlpatterns` en `Howarts_app/Howarts_app/urls.py` y confirmar que `/`, `login/`, `casas/` y `casas/<slug:house>/` conservan sus nombres `landing`, `login`, `houses_index` y `house_detail`. (RF-PC-10; RF-PC-12)
- [ ] T-01.2 Inventariar los enlaces actuales de `landing.html` y `house_detail.html` y anotar su destino: ancla, ruta Django o redirección. (RNF-PC-02)
- [ ] T-01.3 Completar en `landing.html` las anclas `#fundadores`, `#deportes`, `#noticias` y `#contacto`, reutilizando `#historia`, `#casas` y `#vida` (vida académica) donde ya existan. (RF-PC-01; RF-PC-10)
- [ ] T-01.4 Verificar los enlaces de retorno del detalle y las redirecciones de `houses_index` y `house_detail` para casa inexistente. (RF-PC-10; HU-PC-03.3)

## 2. ISS-PC-02 — Contenido institucional de la landing

- [ ] T-02.1 Completar el bloque de historia con texto institucional en español y enlace desde `#historia`. (RF-PC-02; HU-PC-02.1)
- [ ] T-02.2 Agregar el bloque de fundadores con los cuatro fundadores asociados a las casas. (RF-PC-03; HU-PC-02.2)
- [ ] T-02.3 Completar `#vida` con el bloque de vida académica y agregar el bloque de deportes como texto informativo, sin datos de estudiantes ni resultados. (RF-PC-05; RF-PC-06; HU-PC-02.3; HU-PC-02.4)
- [ ] T-02.4 Agregar los bloques de noticias y contacto y comprobar que aparezcan en el menú sin acciones de administración ni formulario. (RF-PC-07; RF-PC-08; HU-PC-02.5; HU-PC-02.6)

## 3. ISS-PC-03 — Presentación y detalle de casas

- [ ] T-03.1 Verificar que `HOUSE_DATA` conserve las cuatro claves y los campos `name`, `values`, `why`, `representatives` y `accent`. (RF-PC-09; RNF-PC-05)
- [ ] T-03.2 Revisar las cuatro tarjetas de `#casas` para que usen las claves vigentes y enlacen con `house_detail` de cada casa. (RF-PC-04; HU-PC-03.1)
- [ ] T-03.3 Ajustar `house_detail.html` para mostrar nombre, valores, motivo y representantes desde el contexto de `house_detail`, sin duplicar los textos en la plantilla. (RF-PC-09; HU-PC-03.2)
- [ ] T-03.4 Comprobar que los escudos `static/images/<clave>.png` cargan en las cuatro páginas y alinear el color de acento: actualmente `house-detail.css` fija `--house-accent` por clave y `house_detail.html` no usa `HOUSE_DATA.accent`; el comportamiento esperado es que el color visible coincida con `HOUSE_DATA.accent`. (RF-PC-09; RNF-PC-08)

## 4. ISS-PC-04 — Responsive, idioma y accesibilidad básica

- [ ] T-04.1 Revisar `viewport` y reglas responsive de `landing.css` y `house-detail.css` en landing y detalle; corregir desbordamiento horizontal en pantalla estrecha. (RNF-PC-01; HU-PC-04.1)
- [ ] T-04.2 Verificar `lang`, hitos `header`/`main`/`footer`, orden de encabezados, `alt` de escudos, `aria-hidden` en decorativos y foco visible de enlaces. (RNF-PC-03; HU-PC-04.2)
- [ ] T-04.3 Revisar que la narrativa, los valores y las descripciones estén en español y que solo los nombres de las casas coincidan con `HOUSE_DATA` en inglés, sin añadir catálogos ni conmutador. (RF-PC-11; RNF-PC-04; HU-PC-04.3)
- [ ] T-04.4 Consolidar las inclusiones duplicadas de `house-detail.css` y `house-detail.js` al final de `house_detail.html`, conservando una sola versión de cada recurso. (RNF-PC-08)

## 5. ISS-PC-05 — Verificación y cierre del módulo

- [ ] T-05.1 Escribir pruebas de las rutas públicas: landing anónima, login, listado de casas, cuatro detalles y redirección de clave inexistente. (RNF-PC-02; RNF-PC-07)
- [ ] T-05.2 Escribir pruebas de contenido de casas: cada detalle muestra nombre, valores, motivo, representantes y escudo según `HOUSE_DATA`. (RF-PC-09; RNF-PC-05)
- [ ] T-05.3 Escribir comprobaciones de accesibilidad básica: idioma, hitos, encabezados, textos alternativos y anclas con destino existente. (RNF-PC-03; RNF-PC-07)
- [ ] T-05.4 Ejecutar las pruebas en local y `openspec validate openspec --strict`; registrar rama origen/destino, dependencias, cambios, pruebas y ausencia de migraciones en el PR a `devops`. (RNF-PC-07; RNF-PC-06)
