# Módulo 1 — Portal público y casas: requerimientos

> Requerimientos del portal público de SIG-Hogwarts, derivados de `Context/modulos.md` §1 y de la base técnica ya presente en el repositorio.

## 1. Ficha del módulo

| Campo | Valor |
|---|---|
| Rama | `feature/portal-publico-casas` (creada desde `devops`) |
| PR destino | `devops` |
| Responsables sugeridos (P/C) | `Fernanda32k`, `violetav248` |
| Dependencia | Plataforma base para el enlace de inicio de sesión; desarrollo en paralelo con datos estáticos |
| Orden de integración | 2 (`Context/modulos.md` → Orden recomendado) |
| Base técnica existente | `landing.html`, `house_detail.html`, `HOUSE_DATA`, `css/`, `images/`, `js/` en `static/` |
| Criterios de cierre | Diseño responsive, navegación funcional, contenido en español e inglés donde corresponda, accesibilidad básica |

Fuentes: `Context/modulos.md` §1 y §"Capacidades existentes"; `Howarts_app/Howarts_app/views.py`; `Howarts_app/Howarts_app/urls.py`; `Howarts_app/templates/landing.html`; `Howarts_app/templates/house_detail.html`.

## 2. Alcance

### Incluye

- Landing page con enlace al portal y acceso a las secciones públicas.
- Historia y fundadores.
- Presentación de las cuatro casas y páginas de detalle por casa.
- Vida académica, deportes, noticias y contacto como contenido informativo.
- Navegación entre secciones, casas, detalle de casa e inicio de sesión.
- Textos en español con nombres propios de las casas en inglés; sus valores y descripciones se muestran en español según `HOUSE_DATA`.
- Diseño responsive y accesibilidad básica sobre las plantillas existentes.

### No incluye

- Autenticación, roles o permisos nuevos: se reutiliza la ruta `login` existente.
- Alta, edición o borrado de noticias, contacto o contenido institucional: no hay información que lo requiera.
- Datos de estudiantes, profesores, puntos, calendarios ni resultados deportivos: el deporte aparece solo como contenido informativo.
- Modelos, migraciones, base de datos ni nueva app Django: el contenido es estático.
- Funcionalidad de otras ramas del proyecto.

### Decisiones de alcance

| Tema | Decisión | Motivo |
|---|---|---|
| Noticias | Bloque informativo estático dentro del portal. | `modulos.md` solo lista "Noticias" dentro del alcance; no especifica gestión ni origen de datos. |
| Contacto | Información institucional de contacto, sin formulario ni envío. | No hay requerimiento de mensajería en la fuente. |
| Idiomas | Español para los textos del portal; inglés solo para los nombres propios de las casas. Los valores y descripciones de cada casa se muestran en español, tal como están en `HOUSE_DATA`. No se añade conmutador ES/EN. | Coincide con el contenido actual: la narrativa es española y `HOUSE_DATA` conserva los nombres en inglés con `values`, `why` y `representatives` en español. "Donde corresponda" no implica traducir toda la interfaz. |
| Secciones | Se publican como anclas dentro de `landing.html`, salvo las casas, que ya tienen detalle propio. | Respeta el patrón actual de `#historia`, `#casas` y `#vida` (este último para vida académica) y evita rutas nuevas sin respaldo en la fuente. |

## 3. Usuarios

| Usuario | Necesidad |
|---|---|
| Visitante público | Conocer el colegio, su historia, sus casas y la información de contacto sin iniciar sesión. |
| Usuario con sesión iniciada | Acceder al portal académico desde el enlace existente de inicio de sesión. |

No se definen permisos nuevos: todo el contenido del módulo es público; el único enlace privado es `login`.

## 4. Requerimientos funcionales

| ID | Requerimiento | Prioridad |
|---|---|---|
| RF-PC-01 | El portal presenta una landing page accesible sin autenticación, con identidad institucional y acceso al resto de secciones. | Alta |
| RF-PC-02 | El portal presenta la historia de Hogwarts desde la landing. | Alta |
| RF-PC-03 | El portal presenta a los fundadores como parte del contenido institucional. | Media |
| RF-PC-04 | El portal presenta las cuatro casas (Gryffindor, Hufflepuff, Ravenclaw y Slytherin) con acceso a cada detalle. | Alta |
| RF-PC-05 | El portal presenta la vida académica como contenido informativo. | Media |
| RF-PC-06 | El portal presenta los deportes como contenido informativo, sin gestión de equipos ni resultados. | Media |
| RF-PC-07 | El portal presenta noticias institucionales como contenido informativo. | Media |
| RF-PC-08 | El portal presenta información de contacto institucional. | Media |
| RF-PC-09 | Cada casa dispone de una página de detalle con nombre, valores, motivo, representantes y escudo, usando `HOUSE_DATA` como fuente de los textos. El color de acento esperado es `HOUSE_DATA.accent`; actualmente no se inyecta en la plantilla y se define por clave en `static/css/house-detail.css`. | Alta |
| RF-PC-10 | La navegación conecta landing, secciones, listado de casas, detalle de casa y login; una casa inexistente redirige a la landing. | Alta |
| RF-PC-11 | Los textos institucionales, los valores y las descripciones de las casas están en español; solo los nombres propios de las casas se mantienen en inglés, según `HOUSE_DATA`. | Alta |
| RF-PC-12 | El enlace de inicio de sesión reutiliza la ruta `login` existente y no introduce otro mecanismo de acceso. | Alta |

## 5. Requerimientos no funcionales

| ID | Requerimiento |
|---|---|
| RNF-PC-01 | **Responsive:** las vistas del portal se adaptan a móvil, tableta y escritorio con los estilos ya cargados en `landing.html` y `house_detail.html`. |
| RNF-PC-02 | **Navegación funcional:** todos los enlaces y anclas resuelven a una sección, ruta o redirección prevista; no quedan enlaces rotos. |
| RNF-PC-03 | **Accesibilidad básica:** idioma declarado, hitos `header`/`main`/`footer`, encabezados jerárquicos, texto alternativo en imágenes informativas, `aria-hidden` en elementos decorativos y foco visible para enlaces. |
| RNF-PC-04 | **Contenido bilingüe:** los nombres propios de las casas se mantienen en inglés; sus valores y descripciones, junto con la narrativa institucional, se mantienen en español de forma consistente en todas las vistas. |
| RNF-PC-05 | **Reutilización:** se conservan `HOUSE_DATA`, las plantillas y los recursos de `static/` existentes; no se crea una app Django, un modelo ni una migración para este módulo. |
| RNF-PC-06 | **Seguridad y privacidad:** el portal público no muestra datos de usuarios ni requiere permisos nuevos; la autenticación sigue siendo la ya implementada en la base. |
| RNF-PC-07 | **Verificación:** hay pruebas automatizadas de rutas, contenido de casas y accesibilidad básica, según el contrato mínimo de `Context/modulos.md`. |
| RNF-PC-08 | **Recursos:** se usan los CSS, JS, imágenes y dependencias ya presentes en `static/` y en las plantillas; no se añaden librerías nuevas. |

## 6. Fuente de datos y modelo de contenido

No hay entidades persistentes nuevas. La información se organiza así:

| Contenido | Fuente | Responsable de lectura |
|---|---|---|
| Casas: `name`, `values`, `why`, `representatives`, `accent` | `HOUSE_DATA` en `Howarts_app/Howarts_app/views.py` | `house_detail` |
| Escudos de casa | `static/images/<clave>.png` | `house_detail.html` |
| Historia, fundadores, vida académica, deportes, noticias y contacto | Bloques de contenido en `landing.html` | Vista `landing` (`TemplateView`) |
| Estilos y comportamiento de detalle | `static/css/landing.css`, `static/css/house-detail.css`, `static/js/house-detail.js` | Plantillas |

Estado actual del color de acento: `HOUSE_DATA` contiene el campo `accent` y la vista pasa el diccionario de la casa al contexto, pero `house_detail.html` no lo utiliza y `static/css/house-detail.css` define `--house-accent` por clave. El comportamiento esperado del módulo es que el color visible coincida con `HOUSE_DATA.accent`, ya sea inyectándolo en la plantilla o sincronizando los valores del CSS.

Si en el futuro el contenido institucional necesita administración o persistencia, se decide en un cambio separado: este módulo no crea tablas por adelantado.

## 7. Integración

| Elemento | Relación |
|---|---|
| Ruta `login` | Único destino privado enlazado desde el portal; no se modifica. |
| `Context/modulos.md` §11 (Admisiones) | Módulo posterior que depende del portal; aquí solo se declara la relación, no se implementa. |
| Ramas paralelas | Este módulo no toca modelos ni migraciones, por lo que no comparte esquema con otros módulos. |

## 8. Criterios de cierre derivados

1. Las nueve áreas de contenido del alcance están visibles y navegables.
2. Las cuatro páginas de detalle cargan sus datos desde `HOUSE_DATA` y muestran su escudo.
3. La navegación funciona en móvil y escritorio; no hay enlaces muertos.
4. El contenido respeta el criterio de idioma de la sección 2.
5. La accesibilidad básica de RNF-PC-03 está verificada por pruebas.
