## Purpose

Dar al Enfermero una vista diaria de su trabajo y a la dirección una visión global de la actividad de la enfermería, garantizando además que se pueda revisar quién accedió a la información médica.

## ADDED Requirements

### Requirement: Dashboard del Enfermero
El sistema DEBE (MUST) mostrar en el dashboard del Enfermero las citas del día, los estudiantes hospitalizados en este momento y las alertas de stock bajo. (RF-ENF-18; HU-ENF-06.1)

#### Scenario: Enfermero entra al dashboard
- **WHEN** un usuario del grupo `enfermero` abre su dashboard
- **THEN** ve el número y la lista de citas de hoy, los hospitalizados actuales y los medicamentos con stock bajo

#### Scenario: Sin datos
- **WHEN** no hay citas hoy, hospitalizados ni alertas
- **THEN** cada bloque del dashboard muestra un mensaje vacío en lugar de un error

### Requirement: Reportes de atenciones y consumo
El sistema DEBE (MUST) ofrecer al Enfermero y al Director reportes de atenciones por tipo, por casa y por periodo, de hospitalizaciones y de consumo de medicamentos. (RF-ENF-16; HU-ENF-06.2)

#### Scenario: Atenciones por tipo y casa
- **WHEN** el Director abre el reporte de atenciones del último mes
- **THEN** ve los totales de atenciones agrupados por tipo y por casa

#### Scenario: Consumo de medicamentos
- **WHEN** el Enfermero abre el reporte de consumo de un periodo
- **THEN** ve la cantidad entregada de cada medicamento en ese periodo

### Requirement: Filtros de reportes
El sistema DEBE (MUST) permitir filtrar los reportes por rango de fechas y por casa. (RF-ENF-16; EP-ENF-06)

#### Scenario: Filtro por casa y fechas
- **WHEN** el Director filtra el reporte por la casa "Slytherin" y un rango de fechas
- **THEN** los totales solo incluyen atenciones de estudiantes de Slytherin dentro de ese rango

#### Scenario: Rango de fechas inválido
- **WHEN** la fecha final del filtro es anterior a la inicial
- **THEN** el sistema avisa del rango inválido y no calcula el reporte

### Requirement: Reportes del Subdirector solo con totales
El sistema DEBE (MUST) permitir al Subdirector ver los reportes agregados y NO DEBE (MUST NOT) mostrarle nombres de estudiantes ni diagnósticos. (RF-ENF-16; EP-ENF-06)

#### Scenario: Subdirector abre un reporte
- **WHEN** el Subdirector abre el reporte de atenciones
- **THEN** ve solo cifras totales por tipo, casa y periodo
- **AND** no ve nombres, diagnósticos ni enlaces a historias individuales

### Requirement: Consulta del registro de auditoría
El sistema DEBE (MUST) permitir al Director y al Enfermero ver quién consultó o modificó la historia médica de un estudiante y cuándo. (RF-ENF-17; HU-ENF-06.3)

#### Scenario: Director revisa accesos
- **WHEN** el Director abre la auditoría de la historia de un estudiante
- **THEN** ve la lista de accesos con usuario, fecha y hora y acción, del más reciente al más antiguo

### Requirement: Auditoría no editable
El sistema NO DEBE (MUST NOT) permitir crear manualmente, editar ni borrar registros de auditoría desde la aplicación. (RF-ENF-17; EP-ENF-06)

#### Scenario: Intento de modificar la auditoría
- **WHEN** cualquier usuario intenta editar o eliminar un registro de auditoría
- **THEN** el sistema no ofrece la acción y rechaza la petición directa

### Requirement: Totales para el módulo de Dashboard
El sistema DEBE (MUST) exponer al módulo 12 (Dashboard y reportes) solo totales agregados de la enfermería y NO DEBE (MUST NOT) entregarle datos clínicos individuales. (RF-ENF-16; §8 Dependencias)

#### Scenario: Consulta desde el módulo 12
- **WHEN** el módulo de Dashboard solicita los indicadores de la enfermería
- **THEN** recibe únicamente totales (atenciones, hospitalizados, consumo) sin nombres ni diagnósticos
