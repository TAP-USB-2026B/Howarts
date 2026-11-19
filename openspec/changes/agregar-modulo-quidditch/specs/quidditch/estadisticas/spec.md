## Purpose

Registrar y mostrar las estadísticas individuales de cada jugador (goles marcados, capturas de Snitch y partidos jugados) calculadas siempre desde los resultados persistidos, sin datos ficticios.

## ADDED Requirements

### Requirement: Estadísticas calculadas desde resultados reales
El sistema DEBE (MUST) calcular las estadísticas de cada jugador (goles, capturas de Snitch, partidos jugados) desde los registros de partidos y resultados persistidos en la base de datos. NO DEBE (MUST NOT) mostrar estadísticas hardcoded ni inventadas. (RF-QUI-11; RNF-QUI-04; HU-QUI-04.1)

#### Scenario: Estadísticas de un jugador con partidos
- **WHEN** cualquier usuario autenticado abre el perfil deportivo de un jugador que ha jugado tres partidos y marcó dos goles
- **THEN** el sistema muestra: 3 partidos jugados, 2 goles, 0 capturas de Snitch

#### Scenario: Jugador sin partidos
- **WHEN** se consultan las estadísticas de un jugador recién inscrito que no ha jugado ningún partido
- **THEN** el sistema muestra: 0 partidos, 0 goles, 0 capturas de Snitch

### Requirement: Estadísticas por temporada
El sistema DEBE (MUST) mostrar las estadísticas filtradas por temporada activa. (RF-QUI-11; HU-QUI-04.1)

#### Scenario: Filtro de temporada
- **WHEN** un usuario consulta las estadísticas de un jugador que ha jugado en dos temporadas
- **THEN** el sistema muestra las estadísticas de la temporada seleccionada por separado

### Requirement: Consulta de estadísticas del equipo
El sistema DEBE (MUST) permitir al Capitán y al Jefe de Casa ver el ranking de estadísticas del equipo. (RF-QUI-11)

#### Scenario: Ranking de goleadores del equipo
- **WHEN** el Capitán de Slytherin consulta las estadísticas del equipo
- **THEN** ve el listado de jugadores ordenado por goles marcados en la temporada actual
