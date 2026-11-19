## Purpose

Garantizar que cada rol de Hogwarts acceda y gestione solo lo que le corresponde dentro del módulo de Quidditch, que la inscripción de jugadores esté restringida por casa y que cada registro deportivo conserve su autor y sus fechas.

## ADDED Requirements

### Requirement: Acceso solo con sesión iniciada
El sistema DEBE (MUST) exigir sesión iniciada en todas las páginas del módulo de Quidditch; un visitante anónimo DEBE (MUST) ser redirigido al login. (§3 Roles y permisos)

#### Scenario: Visitante anónimo
- **WHEN** un usuario sin sesión abre cualquier página del módulo de Quidditch
- **THEN** el sistema lo redirige a la página de login

### Requirement: Gestión exclusiva del Capitán sobre su equipo
El sistema DEBE (MUST) permitir solo al Capitán activo de un equipo inscribir y dar de baja jugadores de ese equipo y programar sus entrenamientos. Cualquier otro rol NO DEBE (MUST NOT) poder realizar estas acciones. (RNF-QUI-02; §3)

#### Scenario: Capitán gestiona su equipo
- **WHEN** el Capitán de Gryffindor inscribe a un jugador de Gryffindor
- **THEN** la operación se completa exitosamente

#### Scenario: Capitán de otra casa intenta gestionar
- **WHEN** el Capitán de Slytherin intenta inscribir un jugador en el equipo de Gryffindor
- **THEN** el sistema responde 403

#### Scenario: Jefe de Casa intenta gestionar plantilla
- **WHEN** el Jefe de Casa intenta modificar directamente la plantilla del equipo
- **THEN** el sistema responde 403 (el Jefe de Casa solo confirma el cambio de Capitán)

### Requirement: Partidos administrados por Jefe de Casa y Director
El sistema DEBE (MUST) permitir solo al Director y al Jefe de Casa programar y cambiar el estado de los partidos. Ningún otro rol DEBE (MUST NOT) poder hacerlo. (RNF-QUI-03; RF-QUI-08; §3)

#### Scenario: Estudiante intenta programar partido
- **WHEN** un usuario del grupo `estudiante` intenta crear un partido
- **THEN** el sistema responde 403

#### Scenario: Director programa partido
- **WHEN** el Director crea un partido entre dos equipos
- **THEN** la operación se completa exitosamente

> **Dependencia abierta — Estudiantes y permisos (DEP-QUI-01)**: la validación de que el Jefe de Casa solo programa partidos que involucren a su equipo queda abierta hasta que el módulo 2 entregue la casa asignada a cada jefe de casa.

### Requirement: Restricción de inscripción por casa validada en el servidor
El sistema NO DEBE (MUST NOT) inscribir a un estudiante en un equipo cuya casa sea distinta a la del estudiante; la validación DEBE (MUST) hacerse en el servidor, no solo en el formulario. (RNF-QUI-01; RF-QUI-03)

#### Scenario: Validación de casa en el servidor
- **WHEN** un Capitán envía directamente una petición POST para inscribir a un estudiante de otra casa
- **THEN** el sistema rechaza la operación con un error de validación, sin crear el registro

### Requirement: Consulta del calendario y la tabla de posiciones sin restricción de rol
El sistema DEBE (MUST) permitir a cualquier usuario autenticado (independientemente de su rol) consultar el calendario de partidos, los resultados y la tabla de posiciones. (RF-QUI-13)

#### Scenario: Rol de conserje consulta el calendario
- **WHEN** un usuario del grupo `conserje` abre el calendario de partidos
- **THEN** ve el calendario completo sin restricciones

### Requirement: Trazabilidad de los registros deportivos
El sistema DEBE (MUST) guardar, en cada entrenamiento, resultado de partido y cambio de estado, el usuario autor, la fecha de creación y la fecha de última modificación, asignados automáticamente. (RNF-QUI-05; §3)

#### Scenario: Registro de un resultado
- **WHEN** el Jefe de Casa registra el resultado de un partido
- **THEN** el registro guarda al Jefe de Casa como autor y la fecha de creación sin que él las escriba
