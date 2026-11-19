## Purpose

Permitir la consulta y edición del perfil completo de un estudiante (datos personales, casa, año académico, estado, varita y mascota) con control de acceso por rol.

## ADDED Requirements

### Requirement: Ver perfil completo del estudiante
El sistema DEBE (MUST) mostrar el perfil de un estudiante con nombre, apellido, username, casa, año académico, estado, varita y mascota a cualquier usuario autenticado con rol de gestión. (RF-ESP-01)

#### Scenario: Director consulta perfil de estudiante
- **WHEN** el Director abre el perfil de un estudiante
- **THEN** ve todos los campos: nombre, casa, año, estado, varita y mascota

#### Scenario: Estudiante consulta su propio perfil
- **WHEN** el estudiante abre `/perfiles/me/`
- **THEN** ve su propio perfil completo sin poder editar casa ni estado

#### Scenario: Perfil sin datos completos
- **WHEN** un estudiante no tiene `StudentProfile` creado
- **THEN** el sistema muestra un aviso de que el perfil está incompleto

### Requirement: Editar perfil (Director y Subdirector)
El sistema DEBE (MUST) permitir al Director y al Subdirector editar cualquier campo del perfil de cualquier estudiante. (RF-ESP-02)

#### Scenario: Director cambia el año académico
- **WHEN** el Director cambia el año de un estudiante de 3 a 4
- **THEN** el cambio se guarda, aparece en el perfil y queda registrado en el historial

#### Scenario: Año fuera de rango rechazado
- **WHEN** el Director intenta guardar año = 8
- **THEN** el sistema rechaza con error de validación

### Requirement: Editar perfil de estudiante de la propia casa (Jefe de Casa)
El sistema DEBE (MUST) permitir al Jefe de Casa editar los campos de varita, mascota y año de los estudiantes de su casa. El sistema NO DEBE (MUST NOT) permitirle editar estudiantes de otras casas. (RF-ESP-02; RNF-ESP-02)

#### Scenario: Jefe de Gryffindor edita estudiante de Gryffindor
- **WHEN** el Jefe de Gryffindor edita la varita de un estudiante de Gryffindor
- **THEN** el cambio se guarda correctamente

#### Scenario: Jefe de Gryffindor intenta editar estudiante de Slytherin
- **WHEN** el Jefe de Gryffindor intenta abrir el formulario de edición de un estudiante de Slytherin
- **THEN** el sistema responde 403

### Requirement: Listar estudiantes con filtros
El sistema DEBE (MUST) permitir listar estudiantes con filtros combinables por casa, año académico y estado. (RF-ESP-03)

#### Scenario: Filtro por casa
- **WHEN** el Director filtra estudiantes por casa = Hufflepuff
- **THEN** solo aparecen estudiantes cuya casa sea Hufflepuff

#### Scenario: Jefe de Casa solo ve su casa en el listado
- **WHEN** el Jefe de Ravenclaw abre el listado de estudiantes
- **THEN** solo ve estudiantes de Ravenclaw, sin opción de cambiar el filtro de casa
