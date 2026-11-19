## Why

`Context/modulos.md` §1 define el módulo *Portal público y casas* como la cara pública de SIG-Hogwarts: landing, historia, fundadores, presentación de casas, vida académica, deportes, noticias, contacto y páginas de detalle por casa. La base ya contiene `landing.html`, `house_detail.html`, `HOUSE_DATA`, CSS e imágenes en `static/`, pero faltan varias secciones del alcance y una definición verificable de navegación, idioma y accesibilidad. El análisis está en `portal-publico-casas/portal-publico-casas/1-requerimientos.md` y `2-epicas-historias-usuario.md`; este cambio lo convierte en especificaciones comprobables antes de implementar.

## What Changes

- Landing pública sin autenticación con las secciones de historia, fundadores, vida académica, deportes, noticias y contacto (RF-PC-01 a 03, RF-PC-05 a 08; HU-PC-01.1, HU-PC-02.1 a 02.6).
- Presentación de las cuatro casas y detalle por casa alimentado desde `HOUSE_DATA` y los escudos de `static/images/` (RF-PC-04, RF-PC-09; HU-PC-03.1, HU-PC-03.2).
- Navegación entre anclas, listado, detalle y la ruta `login` ya existente, con redirección prevista para casas inexistentes (RF-PC-10, RF-PC-12; HU-PC-01.2, HU-PC-01.3, HU-PC-03.3).
- Criterio de idioma: textos institucionales, valores y descripciones de casas en español; solo los nombres propios de las casas en inglés, sin conmutador nuevo (RF-PC-11, RNF-PC-04; HU-PC-04.3).
- Responsive y accesibilidad básica sobre las plantillas y estilos actuales (RNF-PC-01, RNF-PC-03; HU-PC-04.1, HU-PC-04.2).
- Pruebas de rutas, contenido y accesibilidad según el contrato mínimo de `Context/modulos.md` (RNF-PC-07).
- **Sin cambios incompatibles (no BREAKING)**: no se modifica el login, los roles, los modelos ni las migraciones.

## Capabilities

### New Capabilities

- `portal-publico-casas/landing-y-navegacion`: landing pública, anclas, enlaces y reutilización de la ruta de acceso.
- `portal-publico-casas/secciones-institucionales`: historia, fundadores, vida académica, deportes, noticias y contacto como contenido estático.
- `portal-publico-casas/casas`: presentación de las cuatro casas y detalle desde `HOUSE_DATA`.
- `portal-publico-casas/interfaz-y-contenido`: responsive, accesibilidad básica, idioma y uso de recursos existentes.

### Modified Capabilities

<!-- Ninguna: es la primera especificación del módulo en OpenSpec. -->

## Impact

- **Código**: cambios en `Howarts_app/templates/landing.html`, `Howarts_app/templates/house_detail.html`, estilos y recursos de `Howarts_app/static/`; revisión de `Howarts_app/Howarts_app/urls.py` y `Howarts_app/Howarts_app/views.py` sin cambiar contratos. No se crea una app Django.
- **Datos**: ninguno. No hay modelos, tablas ni migraciones; `HOUSE_DATA` sigue siendo la fuente de las casas y el contenido institucional permanece en las plantillas.
- **Dependencias**: enlace de inicio de sesión ya disponible (DEP-PC-01) y datos/escudos ya disponibles (DEP-PC-02). No hay dependencias abiertas hacia otros módulos.
- **Otras integraciones**: según `Context/modulos.md` §11, Admisiones depende de este portal; no se implementa aquí.
- **Integración**: rama `feature/portal-publico-casas` → PR a `devops`, orden de integración 2.
