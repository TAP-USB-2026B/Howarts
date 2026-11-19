## Purpose

Formalizar la asignación del Jefe de Casa a cada una de las cuatro casas y proveer la fuente de verdad que todos los demás módulos consumen para saber qué casa gestiona un usuario del grupo `jefe_casa`.

## ADDED Requirements

### Requirement: Asignar Jefe de Casa a una casa (Director)
El sistema DEBE (MUST) permitir solo al Director asignar a un usuario del grupo `jefe_casa` como responsable activo de una casa. Si la casa ya tiene un jefe activo, el sistema DEBE (MUST) desactivar el anterior y activar el nuevo en la misma operación. (RF-ESP-07)

#### Scenario: Director asigna nuevo jefe de Gryffindor
- **WHEN** el Director asigna a un usuario como jefe de Gryffindor cuando ya hay uno activo
- **THEN** el jefe anterior queda con `active=False` y el nuevo queda con `active=True`
- **AND** la operación queda registrada con fecha y usuario responsable

#### Scenario: Usuario sin grupo jefe_casa asignado como jefe
- **WHEN** el Director intenta asignar como jefe a un usuario que no pertenece al grupo `jefe_casa`
- **THEN** el sistema rechaza la operación con un error de validación

#### Scenario: Rol no-Director intenta asignar jefe
- **WHEN** un Subdirector intenta hacer la asignación
- **THEN** el sistema responde 403

### Requirement: Ver jefes de casa activos
El sistema DEBE (MUST) mostrar el jefe de casa activo de cada una de las cuatro casas. (RF-ESP-08)

#### Scenario: Listado de jefes de casa
- **WHEN** cualquier usuario autenticado abre la página de jefes de casa
- **THEN** ve las cuatro casas con el nombre de su jefe activo (o "Sin asignar" si no hay ninguno)

### Requirement: Jefe de Casa consulta su casa asignada
El sistema DEBE (MUST) permitir al Jefe de Casa ver qué casa tiene asignada y listar los estudiantes de esa casa. Si no tiene casa asignada DEBE (MUST) mostrar un aviso. (HU-ESP-03.2)

#### Scenario: Jefe de Hufflepuff consulta su casa
- **WHEN** el Jefe de Hufflepuff abre `/perfiles/mi-casa/`
- **THEN** ve la casa Hufflepuff y la lista de sus estudiantes activos

#### Scenario: Usuario jefe_casa sin asignación activa
- **WHEN** un usuario del grupo `jefe_casa` sin `JefeDeCasaAssignment` activo abre `/perfiles/mi-casa/`
- **THEN** el sistema muestra un aviso de que no tiene casa asignada y sugiere contactar al Director
