## Purpose

Construir el horario semanal del colegio asignando a cada curso sus bloques de clase con día, hora y aula, evitando choques de aula, de docente y de año académico, y ofreciendo a cada estudiante y profesor su horario consolidado.

## ADDED Requirements

### Requirement: Bloques de clase por curso
El sistema DEBE (MUST) permitir al Director y al Subdirector asignar a un curso uno o más bloques de clase, cada uno con día de la semana, hora de inicio, hora de fin y aula. (RF-ACA-08; HU-ACA-03.1)

#### Scenario: Asignación de un bloque
- **WHEN** el Subdirector asigna al curso de Encantamientos de Primer Año el bloque del lunes de 08:00 a 09:30 en el Aula de Encantamientos
- **THEN** el bloque queda registrado y aparece en el horario del curso

#### Scenario: Hora de fin anterior a la de inicio
- **WHEN** el Subdirector intenta crear un bloque cuya hora de fin es anterior a su hora de inicio
- **THEN** el sistema rechaza la operación con un error de validación

### Requirement: Sin choque de aula
El sistema NO DEBE (MUST NOT) permitir dos bloques de clase que usen la misma aula en el mismo día con horarios que se solapen. (RF-ACA-09; HU-ACA-03.1)

#### Scenario: Aula ocupada
- **WHEN** el Subdirector intenta asignar un bloque en el Aula de Pociones el martes de 10:00 a 11:30 y esa aula ya tiene clase el martes de 10:30 a 12:00
- **THEN** el sistema rechaza la operación e indica el curso que ocupa el aula

### Requirement: Sin choque de docente
El sistema NO DEBE (MUST NOT) permitir que el mismo docente responsable tenga dos bloques de clase solapados en el mismo día. (RF-ACA-09; HU-ACA-03.1)

#### Scenario: Docente con dos clases a la vez
- **WHEN** el Subdirector intenta asignar un bloque a un curso cuyo docente ya tiene otra clase en ese día y hora
- **THEN** el sistema rechaza la operación e indica el conflicto del docente

### Requirement: Sin choque de año académico
El sistema NO DEBE (MUST NOT) permitir dos bloques solapados de cursos obligatorios del mismo año académico, porque todos sus estudiantes están matriculados en ellos. (RF-ACA-09; HU-ACA-03.1)

#### Scenario: Dos obligatorias del mismo año a la misma hora
- **WHEN** el Subdirector intenta asignar Herbología de Segundo Año el miércoles de 09:00 a 10:30, y Transformaciones de Segundo Año ya ocupa ese bloque
- **THEN** el sistema rechaza la operación e indica el choque del año académico

### Requirement: Horario consolidado del estudiante
El sistema DEBE (MUST) mostrar a cada estudiante su horario semanal con materia, hora, aula y docente, construido solo con los cursos en los que tiene matrícula activa. (RF-ACA-10; RNF-ACA-01, RNF-ACA-08; HU-ACA-03.2)

#### Scenario: Estudiante consulta su horario
- **WHEN** un estudiante abre "Mi horario"
- **THEN** ve únicamente los bloques de los cursos en los que está matriculado

#### Scenario: Horario en móvil
- **WHEN** un estudiante abre su horario en una pantalla estrecha
- **THEN** la vista se adapta y no produce desplazamiento horizontal

### Requirement: Horario del profesor limitado a sus cursos
El sistema DEBE (MUST) mostrar al profesor el horario de los cursos de los que es docente responsable, y NO DEBE (MUST NOT) incluir cursos ajenos. (RF-ACA-10; RNF-ACA-01; HU-ACA-03.3)

#### Scenario: Profesor consulta su horario
- **WHEN** un profesor abre su horario
- **THEN** ve solo los bloques de sus cursos asignados
- **AND** desde cada bloque puede abrir la lista de clase de ese curso

### Requirement: Notificación de cambios de horario
El sistema DEBE (MUST) invocar el punto de integración de notificaciones cuando se cree, modifique o elimine un bloque de clase de un curso con estudiantes matriculados. (RF-ACA-24)

#### Scenario: Cambio de bloque notificado
- **WHEN** el Subdirector cambia el día de un bloque de un curso con estudiantes matriculados
- **THEN** el sistema invoca el punto de integración de notificaciones con los estudiantes de ese curso
- **AND** el cambio se guarda aunque el módulo de notificaciones todavía no exista
