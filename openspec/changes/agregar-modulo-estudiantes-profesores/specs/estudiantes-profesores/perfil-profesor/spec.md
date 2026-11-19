## Purpose

Permitir la consulta y edición del perfil de los profesores de Hogwarts (nombre, casa asociada, estado) con control de acceso por rol.

## ADDED Requirements

### Requirement: Ver perfil del profesor
El sistema DEBE (MUST) mostrar el perfil de un profesor con nombre, apellido, username, casa asociada y estado a cualquier usuario autenticado con permisos de gestión. (RF-ESP-04)

#### Scenario: Director consulta perfil de un profesor
- **WHEN** el Director abre el perfil del profesor Snape
- **THEN** ve nombre completo, casa asociada (Slytherin) y estado (activo)

#### Scenario: Profesor consulta su propio perfil
- **WHEN** un profesor abre `/perfiles/me/`
- **THEN** ve su propio perfil y puede editar su casa asociada

### Requirement: Editar perfil de profesor (Director y Subdirector)
El sistema DEBE (MUST) permitir al Director y al Subdirector editar cualquier campo del perfil de un profesor. Un profesor DEBE (MUST) poder editar solo su propia casa asociada. (RF-ESP-05)

#### Scenario: Director desactiva a un profesor
- **WHEN** el Director cambia el estado de un profesor a "inactivo"
- **THEN** el profesor ya no aparece en listados activos y el cambio queda en el historial

#### Scenario: Profesor edita su propia casa asociada
- **WHEN** un profesor cambia su casa asociada
- **THEN** el cambio se guarda y queda registrado

#### Scenario: Profesor intenta editar el perfil de otro profesor
- **WHEN** un profesor intenta acceder al formulario de edición de otro profesor
- **THEN** el sistema responde 403

### Requirement: Listar profesores con filtros
El sistema DEBE (MUST) permitir al Director y Subdirector listar profesores con filtros por casa asociada y estado. (RF-ESP-06)

#### Scenario: Filtro por casa asociada
- **WHEN** el Director filtra profesores por casa = Gryffindor
- **THEN** solo aparecen profesores con casa asociada = Gryffindor
