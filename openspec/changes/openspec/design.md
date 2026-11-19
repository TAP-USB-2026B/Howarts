## Context

Ver `proposal.md` y `portal-publico-casas/portal-publico-casas/1-requerimientos.md` para el análisis completo. Estado actual del código relevante:

- Proyecto Django monolítico con una sola app, `Howarts_app`, y un paquete de proyecto `Howarts_app/Howarts_app/`.
- La landing se sirve con `TemplateView.as_view(template_name='landing.html')` en `urls.py`; `house_detail`, `houses_index`, `login_view`, `logout_view`, `dashboard` y `favicon` están en `views.py`.
- `HOUSE_DATA` en `views.py` contiene `name`, `values`, `why`, `representatives` y `accent` para cuatro claves: `gryffindor`, `hufflepuff`, `ravenclaw`, `slytherin`.
- `landing.html` y `house_detail.html` son plantillas públicas autónomas con Bootstrap 5.3.9, `viewport`, estilos en `static/css/`, escudos en `static/images/` y un script en `static/js/house-detail.js`.
- `base.html` usa AdminLTE 4 y pertenece al flujo autenticado; las páginas públicas no la extienden hoy.
- `settings.py` declara `USE_I18N = True` y `LANGUAGE_CODE = 'en-us'`, pero las plantillas públicas fijan `lang="es"`; este módulo no activa un conmutador de idioma.
- No hay modelos, migraciones ni pruebas específicas para el portal en la rama base.

## Goals / Non-Goals

**Goals:**
- Completar el alcance público de `Context/modulos.md` §1 reutilizando plantillas, datos y recursos existentes.
- Dejar documentada la responsabilidad de cada componente y sus relaciones, sin cambiar la tecnología actual.
- Cumplir responsive, navegación funcional, idioma y accesibilidad básica con pruebas verificables.

**Non-Goals:**
- Crear una app Django, modelos, tablas o migraciones para contenido estático.
- Modificar autenticación, roles, permisos ni `LANGUAGE_CODE`.
- Gestionar noticias, contacto, estudiantes, deportes ni casas desde formularios.
- Incorporar funcionalidad de otros módulos del proyecto.

## Decisions

### D1. Sin app Django nueva
El portal permanece en el proyecto `Howarts_app`: sus rutas y vistas ya viven en `Howarts_app/Howarts_app/urls.py` y `Howarts_app/Howarts_app/views.py`, y sus plantillas en `Howarts_app/templates/`.
- *Alternativa descartada*: crear una app `portal`. Se descarta porque duplicaría la estructura actual y añadiría conflictos de integración sin una necesidad funcional.

### D2. `HOUSE_DATA` como fuente de las casas
El detalle de casa se construye desde `HOUSE_DATA` en `views.py`; los escudos se resuelven desde `static/images/<clave>.png`.
- *Estado actual del color*: `HOUSE_DATA.accent` existe y la vista pasa el diccionario al contexto, pero `house_detail.html` no lo utiliza y `static/css/house-detail.css` fija `--house-accent` por clave.
- *Comportamiento esperado*: el color visible debe coincidir con `HOUSE_DATA.accent`, inyectándolo en la plantilla o sincronizando los valores del CSS.
- *Alternativa descartada*: copiar los textos de casas dentro de `house_detail.html`. Se descarta porque crea dos fuentes de verdad y facilita divergencias.

### D3. Secciones como anclas de la landing
Historia ya tiene ancla (`#historia`) y casas (`#casas`). Los bloques de fundadores, deportes, noticias y contacto se publican como anclas nuevas dentro de `landing.html`, sin rutas Django adicionales. La sección `#vida` existente se completa con el bloque de vida académica; no se crea un ancla `#vida-academica` separada.
- *Alternativa descartada*: una vista y plantilla por sección. No hay información en la fuente que justifique rutas nuevas.

### D4. Las vistas existentes cumplen el rol de controladores
La landing sigue con `TemplateView` y el detalle con `house_detail`. No se crean funciones nuevas en `controllers/` ni capa de servicios: la lógica se reduce a seleccionar un diccionario y renderizar una plantilla.
- *Convención respetada*: `controllers/README.md` indica mantener funciones pequeñas y mover lógica compleja a servicios; aquí no hay lógica compleja.

### D5. Sin base de datos ni migraciones
No hay entidades persistentes. SQLite en desarrollo y PostgreSQL en `devops` permanecen intactos; no se ejecuta `makemigrations` para este módulo.
- Si en el futuro noticias o contacto requieren administración, se decide en un cambio separado.

### D6. Idioma sin framework de traducción
Se mantiene `lang="es"` en las plantillas públicas, narrativa en español y nombres propios de casas en inglés tal como están en `HOUSE_DATA`. Los valores, motivos y representantes de las casas se muestran en español. No se modifica `USE_I18N`, `LANGUAGE_CODE` ni se añaden catálogos.

### D7. Estilos y recursos ya presentes
Se reutilizan `static/css/landing.css`, `static/css/house-detail.css`, `static/js/house-detail.js`, Bootstrap 5.3.9 y las imágenes de `static/images/`. `house_detail.html` tiene inclusiones duplicadas de CSS/JS al final del archivo; se consolidan sin cambiar el comportamiento.

### D8. Accesibilidad sobre la estructura actual
Se conservan o incorporan y se comprueban `lang`, `header`/`main`/`footer`, jerarquía de encabezados, `alt` de escudos, `aria-hidden` de elementos decorativos y foco visible de enlaces.

## Responsabilidad de los componentes

| Componente | ¿Aplica? | Responsabilidad en este módulo |
|---|---|---|
| **Models** | No | No hay entidades persistentes: el contenido es estático y `HOUSE_DATA` es un diccionario en `views.py`. No se crea `models/house.py` ni se exporta nada en `models/__init__.py`. |
| **URLs** | Sí | `Howarts_app/Howarts_app/urls.py` mantiene `/` (landing), `login/`, `casas/` y `casas/<slug:house>/`. Es el único punto de entrada HTTP y define los nombres usados por `{% url %}` en plantillas. |
| **Templates** | Sí | `landing.html` contiene identidad, menú y todas las secciones públicas; `house_detail.html` renderiza el detalle de una casa. Ambas son autónomas (no extienden `base.html`, que es AdminLTE del portal autenticado). |
| **Views** | Sí | `TemplateView` para la landing; `house_detail` selecciona `HOUSE_DATA[house]` y pasa el contexto; `houses_index` redirige a `/#casas`; `favicon` sirve el icono. No se añaden vistas para las secciones. |
| **Database** | No | No hay tablas, campos ni migraciones. La configuración SQLite/PostgreSQL queda sin cambios; el contenido institucional vive en plantillas y el de casas en código. |
| **Controllers** | No como capa nueva | En este proyecto el rol lo cumple `views.py`. `controllers/` se mantiene como convención documentada, pero crear `portal_controller.py` añadiría una capa sin lógica que encapsular. |
| **Static** | Sí | `static/css/` define el diseño responsive y el tema por casa; `static/images/` aporta escudos, castillo, crest y logo; `static/js/house-detail.js` complementa la vista de detalle; `favicon.ico` se sirve por la vista `favicon`. |
| **Datos estáticos (HOUSE_DATA)** | Sí | Fuente única de nombre, valores, motivo, representantes y color de acento previsto de cada casa. Hoy `house_detail.html` no usa `accent` y el CSS lo fija por clave; ver D2. |
| **Idioma** | Sí, sin i18n | Criterio de contenido, no un componente de framework: español en narrativa, valores y descripciones; inglés solo en nombres propios de casas. |
| **Pruebas** | Sí | Verificación de rutas, contexto de casas, anclas y accesibilidad básica; se ubican con el resto de pruebas del proyecto cuando se implementen. |
| **Documentación OpenSpec** | Sí | `openspec/changes/openspec/` contiene propuesta, specs, diseño y tareas; `portal-publico-casas/portal-publico-casas/` contiene requerimientos, HU e issues. No se requiere `openspec/config.yaml` para este cambio: `openspec validate openspec --strict` valida con `.openspec.yaml`. |

## Relaciones entre componentes

```text
Petición HTTP
  → urls.py  (/, login/, casas/, casas/<slug>/)
      → landing: TemplateView → landing.html → static/css + static/images
      → detalle: house_detail() → HOUSE_DATA[slug] → house_detail.html → static/images/<slug>.png
      → login: login_view() existente (DEP-PC-01)
  → respuesta HTML con navegación a anclas de la landing y al portal

portal-publico-casas/portal-publico-casas/  (RF/RNF → HU → ISS)
  → openspec/changes/openspec/  (Spec → design → tasks)
```

La vista nunca consulta la base de datos, la plantilla nunca define los datos de una casa por duplicado y el enlace de acceso nunca apunta a una vista nueva.

## Risks / Trade-offs

- [Duplicidad de textos de casas en plantillas] → el detalle usa siempre `HOUSE_DATA`; las tarjetas de la landing conservan textos propios en español y se revisan en T-03.2 y T-04.3 para que claves y nombres coincidan con ese diccionario y no contradigan su criterio de idioma.
- [Anclas nuevas sin destino] → cada enlace del menú se comprueba contra el documento renderizado en ISS-PC-01.
- [Regresión responsive por cambios de CSS] → se mantiene `viewport` y se verifica en pantalla estrecha en ISS-PC-04.
- [Conflictos al integrar en `devops`] → cambios acotados a plantillas, `HOUSE_DATA`/vistas y enlaces; no hay migraciones que entren en conflicto con otras ramas.
- [Expectativa de un selector ES/EN] → no se implementa porque la fuente distingue nombres propios en inglés y descripciones en español "donde corresponda"; el criterio queda documentado en RF-PC-11 y RNF-PC-04.

## Migration Plan

No aplica: no hay modelos ni migraciones. La integración consiste en revisar `urls.py`/`views.py`, publicar las plantillas y recursos, ejecutar las pruebas y abrir el PR `feature/portal-publico-casas` → `devops`. Rollback: revertir esos cambios de plantillas y enlaces; no hay esquema que deshacer.

## Decisiones registradas

- Formato de noticias y contacto: estático, sin formularios ni administración.
- Idioma: sin conmutador; nombres de casas en inglés y valores, descripciones y narrativa en español, según `HOUSE_DATA` y las plantillas.
- Casas: cuatro claves existentes; `houses_index` conserva su redirección a `/#casas`.
