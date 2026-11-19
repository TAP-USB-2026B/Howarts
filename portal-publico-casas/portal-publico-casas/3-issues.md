# Módulo 1 — Issues: Portal público y casas

> Bloques de implementación derivados de las historias de usuario. Cada issue apunta a sus tareas en [`openspec/changes/openspec/tasks.md`](../../openspec/changes/openspec/tasks.md).

## ISS-PC-01 — Estructura de rutas y navegación del portal

**Descripción:** ordenar los enlaces públicos existentes y completar los anclas necesarios para que landing, secciones, casas, detalle y login formen un recorrido continuo.

**Objetivo:** cumplir la navegación funcional del portal sin crear otro sistema de acceso ni rutas innecesarias.

**Alcance:**
- `Howarts_app/Howarts_app/urls.py` (solo revisión de las rutas existentes).
- `templates/landing.html` y `templates/house_detail.html` (menú, enlaces y anclas).
- Comportamiento de redirección de `houses_index` y `house_detail`.

**Historias relacionadas:** HU-PC-01.1, HU-PC-01.2, HU-PC-01.3, HU-PC-03.3.

**Requerimientos asociados:** RF-PC-01, RF-PC-10, RF-PC-12, RNF-PC-02, RNF-PC-06.

**Criterios de aceptación:**
- La ruta raíz, `login/`, `casas/` y `casas/<slug>/` responden según lo previsto.
- Todas las anclas de la landing existen en el documento.
- Ningún enlace de acceso usa una vista nueva.

**Tareas:** grupo 1 (`T-01.1` a `T-01.4`).

---

## ISS-PC-02 — Contenido institucional de la landing

**Descripción:** completar los bloques de historia, fundadores, vida académica, deportes, noticias y contacto con contenido estático en español.

**Objetivo:** cubrir el alcance informativo del módulo sin introducir gestión de contenido.

**Alcance:**
- `templates/landing.html` (secciones y textos).
- Estilos existentes en `static/css/landing.css`.
- Sin modelos, formularios ni endpoints nuevos.

**Historias relacionadas:** HU-PC-02.1, HU-PC-02.2, HU-PC-02.3, HU-PC-02.4, HU-PC-02.5, HU-PC-02.6.

**Requerimientos asociados:** RF-PC-02, RF-PC-03, RF-PC-05, RF-PC-06, RF-PC-07, RF-PC-08, RF-PC-11.

**Criterios de aceptación:**
- Las seis áreas de contenido están presentes y enlazadas desde el menú.
- Los textos son informativos y no exponen datos privados.
- Deportes y noticias no incorporan funcionalidad de gestión.

**Tareas:** grupo 2 (`T-02.1` a `T-02.4`).

---

## ISS-PC-03 — Presentación y detalle de casas

**Descripción:** conservar la presentación de las cuatro casas y sus páginas de detalle, asegurando que los datos salgan de `HOUSE_DATA` y los escudos de `static/images/`.

**Objetivo:** ofrecer la presentación de casas y el detalle por casa de forma coherente con la base existente.

**Alcance:**
- `Howarts_app/Howarts_app/views.py` (`HOUSE_DATA`, `house_detail`, `houses_index`).
- `templates/house_detail.html` y bloque `#casas` de `landing.html`.
- Recursos `static/images/<clave>.png` y `static/css/house-detail.css`.

**Historias relacionadas:** HU-PC-03.1, HU-PC-03.2.

**Requerimientos asociados:** RF-PC-04, RF-PC-09, RNF-PC-04, RNF-PC-05.

**Criterios de aceptación:**
- Las cuatro claves de casa resuelven a su detalle con nombre, valores, motivo, representantes y escudo.
- El detalle no duplica los datos de `HOUSE_DATA` en la plantilla.
- Una clave desconocida redirige a la landing.

**Tareas:** grupo 3 (`T-03.1` a `T-03.4`).

---

## ISS-PC-04 — Responsive, idioma y accesibilidad básica

**Descripción:** ajustar plantillas y estilos para que el portal sea usable en móvil, con estructura accesible y criterio de idioma consistente.

**Objetivo:** cumplir los criterios de cierre de diseño responsive, contenido bilingüe "donde corresponda" y accesibilidad básica.

**Alcance:**
- `landing.html`, `house_detail.html`, `static/css/landing.css`, `static/css/house-detail.css`.
- Revisión de inclusiones duplicadas de recursos en `house_detail.html`.
- Sin activar un conmutador de idioma ni modificar `LANGUAGE_CODE`.

**Historias relacionadas:** HU-PC-01.1, HU-PC-03.2, HU-PC-04.1, HU-PC-04.2, HU-PC-04.3.

**Seguimiento principal:** HU-PC-01.1 e HU-PC-03.2 se gestionan en ISS-PC-01 e ISS-PC-03; aquí se cubren únicamente sus aspectos de responsive, idioma y accesibilidad.

**Requerimientos asociados:** RNF-PC-01, RNF-PC-03, RNF-PC-04, RF-PC-11, RNF-PC-08.

**Criterios de aceptación:**
- No hay desplazamiento horizontal en pantalla estrecha.
- Se verifican idioma, hitos, encabezados, `alt`, `aria-hidden` y foco visible.
- Los nombres de las casas permanecen en inglés; sus valores, descripciones y el resto del texto están en español, según `HOUSE_DATA`.

**Tareas:** grupo 4 (`T-04.1` a `T-04.4`).

---

## ISS-PC-05 — Verificación y cierre del módulo

**Descripción:** ejecutar pruebas de rutas, contenido y accesibilidad, validar las especificaciones y dejar evidencia local del módulo antes del PR a `devops`.

**Objetivo:** cumplir el contrato mínimo de `Context/modulos.md` sin tocar otros módulos.

**Alcance:**
- Pruebas automatizadas del portal.
- Validación OpenSpec.
- Revisión final de dependencias y documentación del módulo.

**Historias relacionadas:** HU-PC-01.1 a HU-PC-04.3 (cobertura transversal de verificación; no cambia el seguimiento principal de cada historia).

**Requerimientos asociados:** RNF-PC-02, RNF-PC-05, RNF-PC-06, RNF-PC-07.

**Criterios de aceptación:**
- Las pruebas de rutas, casas y accesibilidad pasan.
- `openspec validate openspec --strict` termina sin errores.
- El PR documenta rama origen/destino, dependencias, cambios y pruebas ejecutadas.

**Tareas:** grupo 5 (`T-05.1` a `T-05.4`).
