# Módulo 1 — Épicas e historias de usuario: Portal público y casas

> Historias derivadas de [`1-requerimientos.md`](1-requerimientos.md). Cada HU cita los requisitos que satisface y se vincula a un issue en [`3-issues.md`](3-issues.md).

## EP-PC-01 — Portal público y navegación

Como visitante, quiero una puerta de entrada clara al colegio, para conocerlo y acceder al portal cuando tenga sesión.

### HU-PC-01.1 — Explorar la landing

**Como** visitante,
**quiero** ver una landing page con la identidad de Hogwarts y un acceso al contenido público,
**para que** pueda comenzar a conocer el colegio sin iniciar sesión.

**Criterios de aceptación:**
- La ruta raíz muestra la landing sin exigir autenticación.
- La página incluye encabezado, contenido principal y pie con la identidad institucional.
- Se ve correctamente en móvil y escritorio.

**Requerimientos:** RF-PC-01, RNF-PC-01, RNF-PC-03.

**Issue:** ISS-PC-01.

### HU-PC-01.2 — Navegar entre secciones

**Como** visitante,
**quiero** moverme entre la landing, las secciones y las casas,
**para que** encuentre la información que busco sin enlaces rotos.

**Criterios de aceptación:**
- Cada enlace del menú lleva a una ancla o ruta existente.
- El acceso a las casas permite volver al listado o a la landing.
- Una casa inexistente redirige a la landing.

**Requerimientos:** RF-PC-10, RNF-PC-02.

**Issue:** ISS-PC-01.

### HU-PC-01.3 — Acceder al portal

**Como** usuario con sesión,
**quiero** usar el enlace de inicio de sesión del portal público,
**para que** llegue al flujo de acceso ya existente.

**Criterios de aceptación:**
- Todos los enlaces de acceso apuntan a la ruta `login` existente.
- No se muestra un formulario de acceso nuevo ni se modifica el flujo actual.

**Requerimientos:** RF-PC-12, RNF-PC-06.

**Issue:** ISS-PC-01.

---

## EP-PC-02 — Contenido institucional

Como visitante, quiero conocer la historia, la vida y la actualidad del colegio, para formarme una idea completa de la comunidad.

### HU-PC-02.1 — Conocer la historia

**Como** visitante,
**quiero** leer la historia de Hogwarts en la landing,
**para que** entienda el origen y la trayectoria del colegio.

**Criterios de aceptación:**
- La sección de historia está enlazada desde la navegación.
- El texto es institucional y está en español.

**Requerimientos:** RF-PC-02, RF-PC-11.

**Issue:** ISS-PC-02.

### HU-PC-02.2 — Conocer a los fundadores

**Como** visitante,
**quiero** encontrar información sobre los fundadores,
**para que** conozca quiénes dieron origen a las cuatro casas.

**Criterios de aceptación:**
- La sección de fundadores existe en la landing y es alcanzable desde el menú.
- Menciona a los cuatro fundadores asociados a las casas presentadas.

**Requerimientos:** RF-PC-03.

**Issue:** ISS-PC-02.

### HU-PC-02.3 — Conocer la vida académica

**Como** visitante,
**quiero** leer sobre la vida académica,
**para que** sepa qué tipo de formación ofrece el colegio.

**Criterios de aceptación:**
- La sección existe como contenido informativo dentro del portal.
- No muestra datos de estudiantes, materias ni calificaciones.

**Requerimientos:** RF-PC-05, RNF-PC-06.

**Issue:** ISS-PC-02.

### HU-PC-02.4 — Conocer los deportes

**Como** visitante,
**quiero** leer sobre los deportes escolares,
**para que** conozca esa parte de la vida del colegio.

**Criterios de aceptación:**
- La sección es informativa y no gestiona equipos, partidos ni resultados.
- No incorpora funcionalidad de otras ramas del proyecto.

**Requerimientos:** RF-PC-06.

**Issue:** ISS-PC-02.

### HU-PC-02.5 — Consultar noticias

**Como** visitante,
**quiero** ver noticias institucionales,
**para que** esté al tanto de la actividad del colegio.

**Criterios de aceptación:**
- Las noticias se muestran como bloque estático en la landing.
- No se ofrecen acciones de alta, edición ni borrado.

**Requerimientos:** RF-PC-07.

**Issue:** ISS-PC-02.

### HU-PC-02.6 — Encontrar contacto

**Como** visitante,
**quiero** encontrar información de contacto institucional,
**para que** sepa cómo dirigirse al colegio.

**Criterios de aceptación:**
- La sección de contacto existe y es alcanzable desde la navegación.
- Presenta datos de contacto en texto, sin formulario ni envío.

**Requerimientos:** RF-PC-08.

**Issue:** ISS-PC-02.

---

## EP-PC-03 — Casas

Como visitante, quiero descubrir las cuatro casas y explorar la que me interesa, para entender la comunidad a la que pertenecería.

### HU-PC-03.1 — Ver la presentación de casas

**Como** visitante,
**quiero** ver una presentación de las cuatro casas,
**para que** compare sus valores antes de abrir una de ellas.

**Criterios de aceptación:**
- Aparecen Gryffindor, Hufflepuff, Ravenclaw y Slytherin.
- Cada tarjeta enlaza con su página de detalle.

**Requerimientos:** RF-PC-04, RNF-PC-05.

**Issue:** ISS-PC-03.

### HU-PC-03.2 — Ver el detalle de una casa

**Como** visitante,
**quiero** abrir la página de detalle de una casa,
**para que** conozca sus valores, motivo, representantes y escudo.

**Criterios de aceptación:**
- La página toma los datos de `HOUSE_DATA` y el escudo de `static/images/`.
- El nombre se muestra en inglés; los valores, el motivo y los representantes se muestran en español, según `HOUSE_DATA`.
- La URL usa la clave de casa (`gryffindor`, `hufflepuff`, `ravenclaw`, `slytherin`).

**Requerimientos:** RF-PC-09, RNF-PC-04, RNF-PC-05.

**Issue:** ISS-PC-03.

### HU-PC-03.3 — Volver desde el detalle

**Como** visitante,
**quiero** volver al listado de casas o a la landing desde el detalle,
**para que** continue explorando el portal.

**Criterios de aceptación:**
- Existe un enlace de retorno al listado de casas y otro a la landing.
- El listado de casas devuelve a la sección `#casas` de la landing.

**Requerimientos:** RF-PC-10, RNF-PC-02.

**Issue:** ISS-PC-01.

---

## EP-PC-04 — Interfaz y contenido

Como visitante, quiero usar el portal en cualquier dispositivo y con tecnologías de asistencia, para que la información sea accesible para todos.

### HU-PC-04.1 — Usar el portal en móvil

**Como** visitante en un teléfono,
**quiero** que la landing y el detalle de casa se adapten a mi pantalla,
**para que** pueda leer y navegar sin desplazamiento horizontal.

**Criterios de aceptación:**
- Las plantillas conservan la etiqueta `viewport` y los estilos responsive existentes.
- La navegación y las tarjetas de casas permanecen utilizables en pantalla estrecha.

**Requerimientos:** RNF-PC-01.

**Issue:** ISS-PC-04.

### HU-PC-04.2 — Navegar con teclado y lector de pantalla

**Como** visitante que usa teclado o lector de pantalla,
**quiero** que la estructura del portal esté correctamente etiquetada,
**para que** pueda identificar secciones, enlaces e imágenes.

**Criterios de aceptación:**
- Se declara el idioma del documento y se usan hitos `header`, `main` y `footer`.
- Los encabezados siguen un orden jerárquico.
- Los escudos informativos tienen `alt`; los elementos decorativos llevan `aria-hidden`.
- Los enlaces mantienen foco visible.

**Requerimientos:** RNF-PC-03.

**Issue:** ISS-PC-04.

### HU-PC-04.3 — Identificar el idioma de cada contenido

**Como** visitante,
**quiero** distinguir los textos institucionales y las descripciones en español de los nombres propios de las casas en inglés,
**para que** entienda que las casas conservan su denominación original.

**Criterios de aceptación:**
- Los nombres de las casas coinciden con `HOUSE_DATA` y se muestran en inglés.
- Los valores, el motivo y los representantes de las casas se muestran en español, según `HOUSE_DATA`.
- El resto de los textos del portal se mantiene en español.

**Requerimientos:** RF-PC-11, RNF-PC-04.

**Issue:** ISS-PC-04.

## Requisitos no funcionales transversales

RNF-PC-07 se verifica en ISS-PC-05 (`T-05.1` a `T-05.4`) y en el requisito `Verificación del portal` de [`interfaz-y-contenido/spec.md`](../../openspec/changes/openspec/specs/portal-publico-casas/interfaz-y-contenido/spec.md). RNF-PC-08 se cubre en `T-03.4`, `T-04.1`, `T-04.4` y en el requisito `Reutilización de la base existente` del mismo spec. No se añaden historias de usuario nuevas.
