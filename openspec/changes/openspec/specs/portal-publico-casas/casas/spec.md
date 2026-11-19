## Purpose

Presentar las cuatro casas y ofrecer una página de detalle por casa usando `HOUSE_DATA` y los recursos gráficos ya existentes, sin duplicar datos ni crear persistencia.

## ADDED Requirements

### Requirement: Presentación de las cuatro casas
El sistema DEBE (MUST) mostrar Gryffindor, Hufflepuff, Ravenclaw y Slytherin en la landing, cada una con enlace a su detalle. (RF-PC-04; RNF-PC-05; HU-PC-03.1)

#### Scenario: Listado de casas
- **WHEN** una persona abre la sección `#casas` de la landing
- **THEN** el sistema muestra las cuatro casas
- **AND** cada tarjeta enlaza con `casas/<clave>/`

### Requirement: Detalle alimentado desde HOUSE_DATA
El sistema DEBE (MUST) construir cada detalle de casa con nombre, valores, motivo y representantes tomados de `HOUSE_DATA`, y NO DEBE (MUST NOT) duplicar esos valores en la plantilla. El color de acento esperado es `HOUSE_DATA.accent`; actualmente `house_detail.html` no lo usa y `static/css/house-detail.css` lo define por clave. (RF-PC-09; RNF-PC-05; HU-PC-03.2)

#### Scenario: Detalle de Gryffindor
- **WHEN** una persona abre `casas/gryffindor/`
- **THEN** el sistema muestra los valores, el motivo y los representantes definidos en `HOUSE_DATA['gryffindor']`, con esos textos en español
- **AND** el color de acento esperado coincide con `HOUSE_DATA['gryffindor']['accent']`

#### Scenario: Todas las claves válidas
- **WHEN** se abren las claves `gryffindor`, `hufflepuff`, `ravenclaw` y `slytherin`
- **THEN** cada página muestra los datos correspondientes de `HOUSE_DATA`

### Requirement: Escudo con texto alternativo
El sistema DEBE (MUST) mostrar el escudo de la casa desde `static/images/<clave>.png` con texto alternativo descriptivo. (RF-PC-09; RNF-PC-03; HU-PC-03.2)

#### Scenario: Escudo del detalle
- **WHEN** una persona abre el detalle de una casa
- **THEN** la imagen del escudo se carga desde `static/images/` y su texto alternativo nombra la casa
