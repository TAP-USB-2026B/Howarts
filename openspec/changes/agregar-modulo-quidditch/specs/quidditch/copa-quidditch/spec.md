## Purpose

Mantener y mostrar la tabla de posiciones de la Copa de Quidditch, calculada automáticamente desde los resultados persistidos, para que todos los usuarios autenticados puedan seguir el estado del torneo.

## ADDED Requirements

### Requirement: Tabla de posiciones calculada desde datos reales
El sistema DEBE (MUST) calcular la tabla de posiciones de la Copa de Quidditch desde los resultados registrados de los partidos: victorias, derrotas, puntos a favor, puntos en contra y diferencia de puntos. NO DEBE (MUST NOT) mostrar una clasificación hardcoded. (RF-QUI-12; RNF-QUI-04; HU-QUI-04.2)

#### Scenario: Tabla con resultados registrados
- **WHEN** cualquier usuario autenticado consulta la tabla de posiciones con dos partidos ya registrados
- **THEN** el sistema muestra las cuatro casas con sus victorias, derrotas, puntos a favor y en contra calculados desde esos resultados

#### Scenario: Tabla sin partidos registrados
- **WHEN** no hay ningún resultado registrado en la temporada
- **THEN** los cuatro equipos aparecen con 0 victorias, 0 derrotas y 0 puntos

### Requirement: Orden de la tabla por victorias y diferencia de puntos
El sistema DEBE (MUST) ordenar la tabla de posiciones primero por número de victorias (descendente) y, en caso de empate, por diferencia de puntos (descendente). (RF-QUI-12; HU-QUI-04.2)

#### Scenario: Desempate por diferencia de puntos
- **WHEN** dos casas tienen el mismo número de victorias pero diferente diferencia de puntos
- **THEN** la casa con mayor diferencia de puntos aparece por encima en la tabla

### Requirement: Actualización automática al registrar resultado
El sistema DEBE (MUST) actualizar la tabla de posiciones en cuanto se registra el resultado de un partido finalizado. (RF-QUI-12; HU-QUI-04.2)

#### Scenario: Resultado que cambia el liderato
- **WHEN** se registra el resultado de un partido y el equipo ganador supera al líder en victorias
- **THEN** la tabla refleja el nuevo orden en la siguiente consulta

### Requirement: Consulta pública de la tabla
El sistema DEBE (MUST) permitir a cualquier usuario autenticado consultar la tabla de posiciones sin restricciones de rol. (RF-QUI-13; HU-QUI-04.2)

#### Scenario: Director consulta la tabla
- **WHEN** un usuario del grupo `director` abre la tabla de posiciones
- **THEN** ve la clasificación completa con los cuatro equipos

#### Scenario: Estudiante consulta la tabla
- **WHEN** un estudiante abre la tabla de posiciones
- **THEN** ve la misma clasificación que el Director
