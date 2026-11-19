## Purpose

Ofrecer una landing pública y un recorrido de navegación completo hacia las secciones del portal, las casas y el acceso ya existente, sin exigir autenticación para consultar el contenido.

## ADDED Requirements

### Requirement: Landing pública sin autenticación
El sistema DEBE (MUST) mostrar la landing en la ruta raíz sin exigir sesión, con identidad institucional, encabezado, contenido principal, pie y enlace al portal. (RF-PC-01; RNF-PC-01; RNF-PC-03; HU-PC-01.1)

#### Scenario: Visita anónima a la raíz
- **WHEN** una persona sin sesión abre la ruta raíz
- **THEN** el sistema muestra la landing con `header`, `main` y `footer`
- **AND** el enlace de acceso al portal está visible

### Requirement: Enlaces y anclas funcionales
El sistema DEBE (MUST) garantizar que cada enlace del menú público apunte a una ancla o ruta existente, y NO DEBE (MUST NOT) dejar destinos sin contenido. (RF-PC-10; RNF-PC-02; HU-PC-01.2)

#### Scenario: Navegación a una sección
- **WHEN** una persona pulsa el enlace "Historia" de la landing
- **THEN** el navegador llega al bloque de historia y el ancla existe en el documento

#### Scenario: Casa inexistente
- **WHEN** una persona abre `casas/<clave-desconocida>/`
- **THEN** el sistema la redirige a la landing

#### Scenario: Volver desde el detalle de casa
- **WHEN** una persona pulsa "Volver a las casas" desde el detalle
- **THEN** el sistema la lleva al listado de casas y este devuelve a la sección `#casas` de la landing

### Requirement: Acceso reutilizado sin nuevo flujo de autenticación
El sistema DEBE (MUST) enlazar la ruta `login` existente desde todos los puntos de acceso del portal público y NO DEBE (MUST NOT) crear otro formulario ni mecanismo de acceso. (RF-PC-12; RNF-PC-06; HU-PC-01.3)

#### Scenario: Enlace de inicio de sesión
- **WHEN** una persona pulsa "Iniciar sesión" o "Acceder al portal"
- **THEN** el navegador abre la ruta `login` ya definida en `Howarts_app/Howarts_app/urls.py`
