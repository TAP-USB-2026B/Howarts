## Purpose

Permitir filtrar indicadores, gráficas y reportes por periodo y por casa, forzando en el servidor el alcance de casa de cada rol.

## ADDED Requirements

### Requirement: Filtro por periodo
El sistema DEBE (MUST) aceptar los parámetros `desde` y `hasta` (formato `AAAA-MM-DD`) y aplicarlos a todos los indicadores con fecha. Si no se envían, DEBE (MUST) usar el 1 de enero y el 31 de diciembre del año en curso. (RF-DASH-07; HU-DASH-04.1)

#### Scenario: Periodo por defecto
- **WHEN** el Bibliotecario abre el panel sin parámetros
- **THEN** los préstamos del periodo corresponden al año en curso

#### Scenario: Periodo inválido
- **WHEN** se envía `desde=2026-12-01&hasta=2026-01-01`
- **THEN** el panel muestra un error de validación y usa el periodo por defecto

### Requirement: Filtro por casa
El sistema DEBE (MUST) permitir a `director`, `subdirector` y `profesor` filtrar por una casa o por todas. (RF-DASH-08; HU-DASH-04.2)

#### Scenario: Director filtra por Slytherin
- **WHEN** el Director abre `/dashboard/?casa=slytherin`
- **THEN** los indicadores por casa muestran solo datos de Slytherin

#### Scenario: Casa inexistente
- **WHEN** se envía `?casa=durmstrang`
- **THEN** el sistema muestra un error de validación y usa "todas"

### Requirement: Casa fija para roles de casa
El sistema NO DEBE (MUST NOT) permitir a `estudiante`, `prefecto` ni `jefe_casa` ver datos de una casa distinta a la suya, aunque cambien el parámetro `casa`. (RF-DASH-08; RNF-DASH-02)

#### Scenario: Estudiante intenta ver otra casa
- **WHEN** un estudiante de Gryffindor abre `/dashboard/?casa=slytherin`
- **THEN** el panel muestra los datos de Gryffindor e ignora el parámetro
