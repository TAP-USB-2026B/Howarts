## Purpose

Permite organizar las ceremonias del año escolar (Selección, banquetes, entrega de la Copa) como eventos especiales con subtipo y un programa de momentos ordenado por hora.

## ADDED Requirements

### Requirement: Ceremonia como tipo de evento
El sistema DEBE (MUST) tratar una ceremonia como un evento de tipo "ceremonia" que aparece en el calendario y respeta las mismas reglas de público, fechas y cancelación que cualquier otro evento. (RF-EVT-07, criterio de aceptación de EP-EVT-02)

#### Scenario: Ceremonia en el calendario
- **WHEN** el Director crea la ceremonia de Selección dirigida a todo el colegio
- **THEN** la ceremonia aparece en el calendario de todos los usuarios con el tipo "ceremonia"

#### Scenario: Ceremonia con fechas inválidas
- **WHEN** se crea una ceremonia con fin anterior al inicio
- **THEN** el sistema rechaza el formulario

### Requirement: Subtipo de ceremonia
El sistema DEBE (MUST) exigir a cada ceremonia un subtipo entre: Selección, banquete de bienvenida, banquete de fin de curso, entrega de la Copa y otra. (RF-EVT-07, HU-EVT-02.1)

#### Scenario: Ceremonia sin subtipo
- **WHEN** el Director guarda una ceremonia sin subtipo
- **THEN** el sistema rechaza el formulario

#### Scenario: Entrega de la Copa
- **WHEN** el Director crea una ceremonia con subtipo "entrega de la Copa"
- **THEN** la ceremonia se guarda con ese subtipo y queda disponible para el módulo 5 (Puntos y Copa)

### Requirement: Programa de la ceremonia
El sistema DEBE (MUST) permitir registrar en una ceremonia un programa de momentos, cada uno con hora, título y descripción, y DEBE (MUST) mostrar los momentos ordenados por hora ascendente. (RF-EVT-07, HU-EVT-02.1, HU-EVT-02.2)

#### Scenario: Momentos registrados en desorden
- **WHEN** el Director agrega los momentos "Banquete" a las 20:00 y "Selección" a las 19:00, en ese orden
- **THEN** el programa muestra primero "Selección" (19:00) y después "Banquete" (20:00)

#### Scenario: Estudiante consulta el programa
- **WHEN** un estudiante del público de la ceremonia abre su detalle
- **THEN** el sistema muestra el programa completo en orden de hora

#### Scenario: Estudiante fuera del público
- **WHEN** un estudiante que no pertenece al público de la ceremonia intenta abrir su detalle
- **THEN** el sistema responde 404

### Requirement: Solo dirección crea ceremonias
El sistema DEBE (MUST) permitir crear, editar y cancelar ceremonias y su programa únicamente a los grupos `director` y `subdirector`. (RF-EVT-07, §3, criterio de aceptación de EP-EVT-02)

#### Scenario: Jefe de casa intenta crear una ceremonia
- **WHEN** un usuario del grupo `jefe_casa` envía un evento de tipo "ceremonia"
- **THEN** el sistema responde 403 y la ceremonia no se guarda

#### Scenario: Subdirector crea una ceremonia
- **WHEN** un usuario del grupo `subdirector` crea un banquete de bienvenida
- **THEN** el sistema guarda la ceremonia
