## Purpose

Garantizar que el portal sea utilizable en distintos dispositivos y con tecnologías de asistencia, manteniendo el criterio de idioma y reutilizando los recursos ya presentes en el proyecto.

## ADDED Requirements

### Requirement: Diseño responsive
El sistema DEBE (MUST) mantener la etiqueta `viewport` y los estilos responsive en la landing y en el detalle de casa, de modo que la navegación y las tarjetas sigan siendo utilizables en pantalla estrecha. (RNF-PC-01; RNF-PC-08; HU-PC-04.1)

#### Scenario: Consulta en móvil
- **WHEN** una persona abre la landing o un detalle de casa en una pantalla estrecha
- **THEN** el contenido se adapta sin desplazamiento horizontal y los enlaces siguen siendo accesibles

### Requirement: Accesibilidad básica
El sistema DEBE (MUST) declarar el idioma del documento, usar hitos `header`, `main` y `footer`, mantener encabezados jerárquicos, dar texto alternativo a las imágenes informativas, marcar como decorativos los elementos correspondientes con `aria-hidden` y garantizar el foco visible en los enlaces. (RNF-PC-03; HU-PC-04.2)

#### Scenario: Estructura de la página
- **WHEN** una persona usa un lector de pantalla en la landing
- **THEN** puede identificar el idioma, los hitos principales y los encabezados en orden

#### Scenario: Navegación por teclado
- **WHEN** una persona recorre los enlaces con el teclado
- **THEN** el foco es visible en cada enlace

### Requirement: Criterio de idioma consistente
El sistema DEBE (MUST) mostrar solo los nombres propios de las casas en inglés; los valores, las descripciones y el resto de los textos del portal DEBEN (MUST) estar en español, según `HOUSE_DATA`. (RF-PC-11; RNF-PC-04; HU-PC-04.3)

#### Scenario: Detalle de casa en ambos idiomas según corresponda
- **WHEN** una persona abre el detalle de Ravenclaw
- **THEN** el nombre "Ravenclaw" aparece en inglés y sus valores (`Ingenio · Curiosidad · Creatividad`), la explicación institucional y el resto del contenido aparecen en español

### Requirement: Reutilización de la base existente
El sistema DEBE (MUST) reutilizar las plantillas, `HOUSE_DATA`, los estilos y las imágenes existentes, y NO DEBE (MUST NOT) crear una app Django, modelos, migraciones ni dependencias nuevas para este módulo. (RNF-PC-05; RNF-PC-08)

#### Scenario: Sin cambios de esquema
- **WHEN** se integra la rama `feature/portal-publico-casas` en `devops`
- **THEN** no hay migraciones nuevas ni cambios en la base de datos

### Requirement: Verificación del portal
El sistema DEBE (MUST) contar con pruebas automatizadas de rutas, contenido de casas y accesibilidad básica antes del Pull Request a `devops`. (RNF-PC-07; RNF-PC-02)

#### Scenario: Pruebas en verde
- **WHEN** se ejecuta la suite del módulo antes del PR
- **THEN** las rutas públicas, los cuatro detalles de casa y las comprobaciones de accesibilidad pasan
