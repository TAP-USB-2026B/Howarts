## Purpose

Calcular los indicadores del dashboard a partir de los datos persistidos de cada módulo, sin valores ficticios y tolerando módulos que aún no están integrados.

## ADDED Requirements

### Requirement: Indicadores calculados desde datos persistidos
El sistema DEBE (MUST) calcular cada indicador consultando los modelos de su módulo de origen. El sistema NO DEBE (MUST NOT) mostrar valores escritos a mano en vistas o plantillas. (RF-DASH-02; RNF-DASH-06; HU-DASH-02.1)

#### Scenario: Total de estudiantes refleja la base de datos
- **WHEN** existen 5 usuarios del grupo `estudiante` con `StudentProfile` y el Director abre su panel
- **THEN** el indicador "Estudiantes activos" muestra 5

#### Scenario: Nuevo estudiante registrado
- **WHEN** se crea un nuevo estudiante con `StudentProfile` en Hufflepuff y el Director recarga el panel
- **THEN** "Estudiantes activos" aumenta en 1 y "Estudiantes por casa" aumenta en 1 para Hufflepuff

#### Scenario: Plantilla sin cifras fijas
- **WHEN** se renderiza el panel de cualquier rol con una base de datos vacía
- **THEN** no aparecen los valores 1,248, 86, 24, 482, 455, 421 ni 398

### Requirement: Módulo de origen no disponible
El sistema DEBE (MUST) mostrar "Sin datos" en cualquier indicador cuyo módulo de origen no esté instalado, sin generar errores en el resto del panel. (RF-DASH-03; RNF-DASH-04; HU-DASH-02.2)

#### Scenario: Biblioteca aún no integrada
- **WHEN** la app `biblioteca` no está en `INSTALLED_APPS` y el Bibliotecario abre su panel
- **THEN** las tarjetas de préstamos, reservas y multas muestran "Sin datos"
- **AND** la página responde 200

### Requirement: Copa de las Casas desde puntos persistidos
El sistema DEBE (MUST) calcular la clasificación de la Copa de las Casas sumando los puntos persistidos del Módulo 5, ordenada de mayor a menor. (RF-DASH-04)

#### Scenario: Clasificación ordenada
- **WHEN** Slytherin tiene 500 puntos y Gryffindor 300 en el Módulo 5
- **THEN** la Copa muestra Slytherin en primer lugar y Gryffindor después

#### Scenario: Módulo de puntos no integrado
- **WHEN** el Módulo 5 no está instalado
- **THEN** la tarjeta de la Copa muestra "Sin datos" en lugar de puntos

### Requirement: Indicadores con consultas agregadas
El sistema DEBE (MUST) resolver cada indicador con consultas agregadas en la base de datos. (RNF-DASH-05)

#### Scenario: Panel del Director con muchos estudiantes
- **WHEN** existen 200 estudiantes y el Director abre su panel
- **THEN** el panel se genera con menos de 25 consultas SQL
