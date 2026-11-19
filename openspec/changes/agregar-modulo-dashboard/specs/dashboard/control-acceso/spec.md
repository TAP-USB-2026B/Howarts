## Purpose

Garantizar que cada rol solo acceda a la información del dashboard que le corresponde, y que los datos sensibles nunca se expongan.

## ADDED Requirements

### Requirement: Sesión obligatoria
El sistema DEBE (MUST) exigir sesión en todas las vistas y endpoints del módulo; un anónimo DEBE (MUST) ser redirigido al login. (RNF-DASH-01)

#### Scenario: Anónimo abre el panel
- **WHEN** un visitante sin sesión abre `/dashboard/`
- **THEN** es redirigido a `/login/`

#### Scenario: Anónimo pide una gráfica
- **WHEN** un visitante sin sesión pide `/dashboard/api/graficas/estudiantes/por_casa/`
- **THEN** recibe 302 hacia `/login/`

### Requirement: Alcance por rol validado en servidor
El sistema NO DEBE (MUST NOT) entregar indicadores, gráficas ni reportes fuera del mapa del rol del usuario, sin importar la URL o los parámetros enviados. (RNF-DASH-02)

#### Scenario: Conserje pide reporte de la Copa
- **WHEN** el Conserje pide `/dashboard/reportes/puntos/copa.csv`
- **THEN** el sistema responde 403

### Requirement: Datos personales solo del propio usuario
Los indicadores personales (préstamos, multas, mensajes) DEBEN (MUST) calcularse solo con los registros del usuario autenticado cuando el rol es `estudiante`.

#### Scenario: Estudiante ve sus préstamos
- **WHEN** un estudiante con 2 préstamos activos abre su panel y otro estudiante tiene 5
- **THEN** su indicador "Mis préstamos activos" muestra 2

### Requirement: Privacidad de datos médicos
El sistema DEBE (MUST) mostrar los datos de Enfermería solo como totales agregados y solo a `enfermero` y `director`. (RNF-DASH-03)

#### Scenario: Subdirector no ve enfermería
- **WHEN** el Subdirector abre su panel
- **THEN** no aparece ningún indicador de Enfermería

#### Scenario: Enfermero ve solo totales
- **WHEN** el Enfermero abre su panel
- **THEN** ve el total de atenciones del periodo sin nombres de estudiantes ni diagnósticos

### Requirement: Login y roles existentes intactos
El sistema NO DEBE (MUST NOT) modificar `login_view`, `logout_view` ni `ROLE_DATA`. (RNF-DASH-07)

#### Scenario: Flujo de login
- **WHEN** se ejecutan las pruebas existentes de login después de integrar el módulo
- **THEN** todas pasan sin cambios
