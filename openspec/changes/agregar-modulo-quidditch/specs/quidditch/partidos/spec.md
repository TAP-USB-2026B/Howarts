## Purpose

Gestionar el calendario de partidos de la Copa de Quidditch, registrar resultados con cálculo automático de puntos y ofrecer la consulta del calendario a todos los usuarios autenticados.

## ADDED Requirements

### Requirement: Programación de partidos por Jefe de Casa y Director
El sistema DEBE (MUST) permitir solo al Jefe de Casa y al Director programar partidos entre dos equipos distintos con fecha, hora, lugar y árbitro. (RF-QUI-08; RNF-QUI-03; HU-QUI-03.1)

#### Scenario: Partido programado exitosamente
- **WHEN** el Director programa un partido entre Gryffindor y Slytherin para el sábado a las 11:00
- **THEN** el partido aparece en el calendario con estado "programado"

#### Scenario: Conflicto de fechas
- **WHEN** se intenta programar un partido para Gryffindor en una fecha en que ese equipo ya tiene otro partido
- **THEN** el sistema rechaza la operación e indica el conflicto

#### Scenario: Partido entre el mismo equipo
- **WHEN** se intenta programar un partido donde los dos equipos son el mismo
- **THEN** el sistema rechaza la operación

> **Dependencia abierta — Estudiantes y permisos (DEP-QUI-01)**: la validación de que el Jefe de Casa solo programa partidos de su equipo queda abierta hasta que el módulo 2 entregue la casa asignada a cada jefe de casa.

### Requirement: Ciclo de estados del partido
El sistema DEBE (MUST) gestionar el estado del partido a través del ciclo: programado → en_juego → finalizado, o cancelado. No DEBE (MUST NOT) permitir retroceder a un estado anterior. (RF-QUI-09; EP-QUI-03)

#### Scenario: Inicio del partido
- **WHEN** el Jefe de Casa o el Director marca el partido como "en juego"
- **THEN** el estado cambia a "en_juego" y no puede volver a "programado"

#### Scenario: Cancelación de partido
- **WHEN** se cancela un partido programado
- **THEN** el estado cambia a "cancelado" y no se puede registrar resultado

### Requirement: Registro de resultado con cálculo automático de puntos
El sistema DEBE (MUST) calcular automáticamente los puntos de cada equipo al registrar el resultado: cada gol vale 10 puntos y la captura de la Snitch vale 150 puntos adicionales para el equipo que la atrape. (RF-QUI-10; HU-QUI-03.2)

#### Scenario: Partido con captura de Snitch
- **WHEN** se registra un resultado con 3 goles de Gryffindor, 1 gol de Slytherin y la Snitch capturada por Gryffindor
- **THEN** los puntos calculados son Gryffindor 180 (3×10 + 150) y Slytherin 10 (1×10)

#### Scenario: Partido sin captura de Snitch
- **WHEN** se registra un resultado con 5 goles de Ravenclaw y 2 de Hufflepuff sin captura de Snitch
- **THEN** los puntos calculados son Ravenclaw 50 (5×10) y Hufflepuff 20 (2×10)

### Requirement: Resultado inmutable con anotaciones de corrección
El sistema NO DEBE (MUST NOT) permitir borrar un resultado registrado; las correcciones se hacen mediante anotaciones que quedan en el historial del partido. (RF-QUI-10)

#### Scenario: Intento de borrado de resultado
- **WHEN** cualquier usuario intenta eliminar un resultado ya registrado
- **THEN** el sistema rechaza la operación

### Requirement: Consulta del calendario por todos los usuarios autenticados
El sistema DEBE (MUST) permitir a cualquier usuario autenticado consultar el calendario de partidos, los resultados y filtrar por equipo, fecha o estado. (RF-QUI-13; HU-QUI-03.3)

#### Scenario: Filtro por equipo
- **WHEN** un estudiante filtra el calendario por el equipo de Ravenclaw
- **THEN** solo aparecen los partidos en que Ravenclaw es local o visitante

#### Scenario: Acceso anónimo
- **WHEN** un visitante sin sesión intenta ver el calendario
- **THEN** el sistema lo redirige al login
