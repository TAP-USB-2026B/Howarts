## Purpose

Garantizar que cada rol de Hogwarts acceda y gestione solo lo que le corresponde dentro del módulo de perfiles, y que toda edición quede trazada con autor y fecha.

## ADDED Requirements

### Requirement: Acceso solo con sesión iniciada
El sistema DEBE (MUST) exigir sesión iniciada en todas las páginas del módulo de perfiles; un visitante anónimo DEBE (MUST) ser redirigido al login. (RNF-ESP-01)

#### Scenario: Visitante anónimo accede a un perfil
- **WHEN** un usuario sin sesión abre cualquier URL del módulo `perfiles`
- **THEN** el sistema lo redirige a la página de login

### Requirement: Aislamiento por casa del Jefe de Casa
El sistema NO DEBE (MUST NOT) permitir al Jefe de Casa ver ni editar estudiantes de casas distintas a la suya. La validación DEBE (MUST) hacerse en el servidor. (RNF-ESP-02)

#### Scenario: Jefe de casa intenta acceder a estudiante de otra casa
- **WHEN** el Jefe de Gryffindor envía una petición GET al perfil de un estudiante de Slytherin
- **THEN** el sistema responde 403, sin exponer ningún dato del estudiante

### Requirement: Trazabilidad de ediciones de perfil
El sistema DEBE (MUST) registrar en `ProfileEditLog` el usuario que hizo la edición, la fecha y los campos modificados en cada operación de escritura sobre un perfil. (RNF-ESP-05)

#### Scenario: Log de edición de perfil de estudiante
- **WHEN** el Director cambia el estado de un estudiante a "graduado"
- **THEN** se crea un registro en `ProfileEditLog` con el Director como `changed_by` y `{"status": ["activo", "graduado"]}` en `fields_changed`

### Requirement: Solo el Director puede asignar jefes de casa
El sistema DEBE (MUST) reservar la asignación de jefes de casa exclusivamente al rol `director`. Ningún otro rol DEBE (MUST NOT) poder realizar esta operación. (RF-ESP-07)

#### Scenario: Subdirector intenta asignar jefe de casa
- **WHEN** el Subdirector intenta POST a la URL de asignación de jefe de casa
- **THEN** el sistema responde 403

### Requirement: Validaciones en servidor para todos los formularios
El sistema DEBE (MUST) validar todos los datos de perfil en el servidor antes de guardar, independientemente de las validaciones del lado cliente. (RNF-ESP-04)

#### Scenario: Envío directo de año inválido vía POST
- **WHEN** un usuario envía directamente una petición POST con `year=99`
- **THEN** el sistema rechaza la operación con un error de validación, sin crear ni modificar ningún registro
