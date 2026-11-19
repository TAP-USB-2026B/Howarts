## Purpose

Abrir los cursos de cada periodo escolar como la combinación de una materia, un año del plan y un periodo, asignarles un docente responsable y matricular a los estudiantes: automáticamente en las obligatorias de su año y por elección propia en las optativas desde Tercer Año.

## ADDED Requirements

### Requirement: Curso único por materia, año y periodo
El sistema DEBE (MUST) identificar un curso por la combinación de materia, año académico (1 a 7) y periodo escolar, y NO DEBE (MUST NOT) permitir dos cursos con la misma combinación. (RF-ACA-04; HU-ACA-02.1)

#### Scenario: Apertura de un curso
- **WHEN** el Subdirector abre el curso de Pociones para Tercer Año en el periodo vigente
- **THEN** el curso queda creado y disponible para asignar docente y matrícula

#### Scenario: Curso duplicado
- **WHEN** el Subdirector intenta abrir un segundo curso de Pociones para Tercer Año en el mismo periodo
- **THEN** el sistema rechaza la operación e indica que ese curso ya existe

#### Scenario: Año académico fuera de rango
- **WHEN** el Subdirector intenta abrir un curso con año académico 8
- **THEN** el sistema rechaza la operación e indica que el plan tiene siete años

#### Scenario: Periodo cerrado
- **WHEN** el Subdirector intenta abrir un curso en un periodo en estado cerrado
- **THEN** el sistema rechaza la operación e indica que el periodo está cerrado

### Requirement: Docente responsable único por curso
El sistema DEBE (MUST) permitir al Director y al Subdirector asignar un único docente responsable a cada curso, y ese docente DEBE (MUST) pertenecer al grupo `profesor`. Un profesor DEBE (MUST) poder tener varios cursos. (RF-ACA-05; HU-ACA-02.2)

#### Scenario: Asignación de docente
- **WHEN** el Subdirector asigna a un usuario del grupo `profesor` como responsable del curso de Pociones de Tercer Año
- **THEN** el curso aparece en la lista "Mis cursos" de ese profesor

#### Scenario: Usuario no docente
- **WHEN** el Subdirector intenta asignar como responsable a un usuario del grupo `bibliotecario`
- **THEN** el sistema rechaza la operación e indica que solo un profesor puede ser docente responsable

#### Scenario: Reasignación del docente
- **WHEN** el Subdirector cambia el docente responsable de un curso
- **THEN** el curso deja de aparecer en "Mis cursos" del docente anterior
- **AND** el sistema guarda el cambio con autor y fecha

> **Dependencia abierta — Estudiantes y profesores (DEP-ACA-02)**: la validación de que el profesor puede impartir esa materia según su perfil docente queda abierta hasta que el módulo 2 entregue el perfil docente.

### Requirement: Matrícula automática en materias obligatorias
El sistema DEBE (MUST) matricular a cada estudiante activo en los cursos de las materias obligatorias de su año académico, y NO DEBE (MUST NOT) crear matrículas duplicadas al repetir la operación. (RF-ACA-06, RF-ACA-07; HU-ACA-02.3)

#### Scenario: Matrícula del año completo
- **WHEN** el Subdirector ejecuta la matrícula automática de Primer Año
- **THEN** cada estudiante activo de Primer Año queda con una matrícula activa en cada curso obligatorio de ese año

#### Scenario: Operación repetida
- **WHEN** el Subdirector ejecuta de nuevo la matrícula automática del mismo año y periodo
- **THEN** el sistema no crea matrículas nuevas y reporta que ya estaban matriculados

> **Dependencia abierta — Estudiantes y profesores (DEP-ACA-01)**: la matrícula automática necesita el año académico del estudiante. Hasta que el módulo 2 lo entregue, los estudiantes sin año quedan en un listado de pendientes y no se matriculan.

### Requirement: Elección de optativas por el estudiante desde Tercer Año
El sistema DEBE (MUST) permitir a un estudiante de Tercer Año o superior inscribirse en materias optativas durante el periodo de inscripción abierto, solo para sí mismo, sin exceder el número máximo de optativas del periodo ni el cupo del curso. (RF-ACA-06, RF-ACA-07; RNF-ACA-01; HU-ACA-02.4)

#### Scenario: Inscripción válida en una optativa
- **WHEN** un estudiante de Cuarto Año se inscribe en Runas Antiguas con cupo disponible y el periodo de inscripción abierto
- **THEN** el sistema crea su matrícula activa en ese curso

#### Scenario: Estudiante de Segundo Año
- **WHEN** un estudiante de Segundo Año intenta inscribirse en una optativa
- **THEN** el sistema rechaza la operación e indica que las optativas están disponibles desde Tercer Año

#### Scenario: Máximo de optativas alcanzado
- **WHEN** un estudiante que ya alcanzó el máximo de optativas del periodo intenta inscribirse en otra
- **THEN** el sistema rechaza la operación e indica el límite alcanzado

#### Scenario: Cupo del curso lleno
- **WHEN** un estudiante intenta inscribirse en una optativa cuyo cupo está completo
- **THEN** el sistema rechaza la operación e indica que no hay cupo

#### Scenario: Inscripción de un tercero
- **WHEN** un estudiante envía una petición para inscribir a otro estudiante en una optativa
- **THEN** el sistema responde 403 y no crea la matrícula

### Requirement: Retiro de una matrícula conservando el historial
El sistema DEBE (MUST) permitir retirar una matrícula marcándola como retirada, sin borrar las calificaciones ni los registros de asistencia asociados. (RF-ACA-07; RNF-ACA-05)

#### Scenario: Retiro de una optativa
- **WHEN** el Subdirector retira la matrícula de un estudiante en una optativa
- **THEN** el estudiante deja de aparecer en la lista de clase activa
- **AND** sus calificaciones y asistencias registradas se conservan
