## Purpose

Mostrar a cada usuario autenticado un panel con los indicadores, gráficas y accesos que corresponden a su rol dentro de Hogwarts.

## ADDED Requirements

### Requirement: Panel según el rol del usuario
El sistema DEBE (MUST) construir el panel de `/dashboard/` a partir del rol del usuario, mostrando solo los indicadores y gráficas declarados para ese rol. (RF-DASH-01; HU-DASH-01.1)

#### Scenario: Director entra al panel
- **WHEN** el usuario `director@howarts.edu.uk` inicia sesión
- **THEN** el panel muestra estudiantes activos, estudiantes por casa, Copa de las Casas, préstamos de biblioteca y eventos del periodo

#### Scenario: Bibliotecario entra al panel
- **WHEN** el usuario `bibliotecario@howarts.edu.uk` inicia sesión
- **THEN** el panel muestra préstamos activos, préstamos vencidos, reservas activas y multas pendientes
- **AND** no muestra la Copa de las Casas ni indicadores académicos

#### Scenario: Estudiante entra al panel
- **WHEN** un estudiante de Ravenclaw inicia sesión
- **THEN** el panel muestra la posición de Ravenclaw en la Copa resaltada, sus préstamos activos, sus multas pendientes y los próximos eventos

### Requirement: Redirección tras el login se conserva
El sistema DEBE (MUST) mantener la URL con nombre `dashboard` como destino del login. (RNF-DASH-07)

#### Scenario: Login exitoso
- **WHEN** un usuario inicia sesión con credenciales válidas
- **THEN** es redirigido a `/dashboard/` y ve su panel

### Requirement: Accesos a los módulos del rol
El sistema DEBE (MUST) seguir mostrando en el panel los accesos a los módulos definidos en `ROLE_DATA[rol]['modules']`. (RF-DASH-10)

#### Scenario: Accesos del Enfermero
- **WHEN** el Enfermero abre su panel
- **THEN** ve los accesos "Enfermería", "Estudiantes", "Citas médicas" y "Reportes"

### Requirement: Usuario sin rol reconocido
El sistema DEBE (MUST) tratar a un usuario sin grupo reconocido como `estudiante`, igual que el comportamiento actual.

#### Scenario: Usuario sin grupo
- **WHEN** un usuario autenticado sin grupos abre `/dashboard/`
- **THEN** ve el panel de estudiante sin datos personales de otros usuarios
