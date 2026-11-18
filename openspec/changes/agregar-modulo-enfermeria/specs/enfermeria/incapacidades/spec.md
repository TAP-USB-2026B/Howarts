## Purpose

Permitir que la enfermería justifique las ausencias de los estudiantes mediante incapacidades con fechas y recomendaciones, sin exponer información médica a profesores ni jefes de casa.

## ADDED Requirements

### Requirement: Emisión de incapacidades
El sistema DEBE (MUST) permitir al Enfermero emitir una incapacidad para un estudiante con fecha de inicio, fecha de fin y recomendaciones, opcionalmente ligada a una atención. Solo el Enfermero DEBE (MUST) poder emitirlas. (RF-ENF-14; HU-ENF-05.1)

#### Scenario: Incapacidad válida
- **WHEN** el Enfermero emite una incapacidad del 10 al 12 de marzo con la recomendación "reposo, sin clases de vuelo"
- **THEN** la incapacidad queda registrada para el estudiante con su autor y fecha de creación

#### Scenario: Otro rol intenta emitir
- **WHEN** un profesor o un jefe de casa intenta emitir una incapacidad
- **THEN** el sistema responde 403

### Requirement: Fechas coherentes
El sistema NO DEBE (MUST NOT) aceptar una incapacidad cuya fecha de fin sea anterior a la fecha de inicio. (RF-ENF-14; EP-ENF-05)

#### Scenario: Fin antes del inicio
- **WHEN** el Enfermero emite una incapacidad con inicio el 12 y fin el 10 del mismo mes
- **THEN** el sistema rechaza la incapacidad con un mensaje de fechas inválidas

#### Scenario: Incapacidad de un solo día
- **WHEN** la fecha de inicio y de fin son iguales
- **THEN** el sistema acepta la incapacidad

### Requirement: Vigencia de la incapacidad
El sistema DEBE (MUST) considerar vigente una incapacidad cuando la fecha actual está entre su fecha de inicio y su fecha de fin, ambas incluidas. Una incapacidad vencida NO DEBE (MUST NOT) aparecer como vigente. (RF-ENF-15; EP-ENF-05)

#### Scenario: Incapacidad vencida
- **WHEN** la fecha de fin de una incapacidad ya pasó
- **THEN** deja de aparecer en las listas de incapacidades vigentes
- **AND** sigue en el historial del estudiante

### Requirement: Consulta sin diagnóstico por profesores y jefes de casa
El sistema DEBE (MUST) mostrar a profesores y jefes de casa las incapacidades vigentes con estudiante, fechas y recomendaciones, y NO DEBE (MUST NOT) mostrarles diagnóstico, síntomas, tratamiento ni tipo de atención. (RF-ENF-15; HU-ENF-05.2)

#### Scenario: Profesor justifica una ausencia
- **WHEN** un profesor abre la lista de incapacidades vigentes
- **THEN** ve estudiante, fecha de inicio, fecha de fin y recomendaciones
- **AND** no ve ningún dato clínico de la atención relacionada

### Requirement: Alcance de la consulta por profesor y jefe de casa
El sistema DEBE (MUST) mostrar al profesor solo las incapacidades vigentes de sus estudiantes y al jefe de casa solo las de estudiantes de su casa; NO DEBE (MUST NOT) mostrarles incapacidades de otros estudiantes. (RF-ENF-15; HU-ENF-05.2; §3 de 1-requerimientos.md)
> **Dependencia abierta — Estudiantes y permisos** (módulo 2, rama `feature/estudiantes-profesores`): se necesita la relación profesor–estudiante (estudiantes asignados a un profesor, DEP-ENF-02) y la casa asignada a cada jefe de casa (DEP-ENF-01). El requisito queda abierto hasta que ese módulo lo entregue.

#### Scenario: Profesor ve solo a sus estudiantes
- **WHEN** un profesor abre la lista de incapacidades vigentes
- **THEN** solo ve incapacidades de los estudiantes que tiene asignados
- **AND** no ve las de estudiantes que no son suyos

#### Scenario: Jefe de casa ve solo su casa
- **WHEN** el jefe de casa de Ravenclaw abre la lista de incapacidades vigentes
- **THEN** solo ve incapacidades de estudiantes de Ravenclaw

### Requirement: Consulta de incapacidades propias
El sistema DEBE (MUST) permitir al estudiante ver todas sus incapacidades, vigentes y pasadas, y NO DEBE (MUST NOT) mostrarle las de otros estudiantes. (RF-ENF-14; HU-ENF-05.3)

#### Scenario: Estudiante consulta sus incapacidades
- **WHEN** un estudiante abre "Mis incapacidades"
- **THEN** ve solo sus incapacidades con fechas, recomendaciones y si están vigentes
