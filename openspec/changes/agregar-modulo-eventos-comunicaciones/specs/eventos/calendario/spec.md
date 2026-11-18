## Purpose

Permite que cada persona del colegio sepa qué ocurre en Hogwarts y cuándo, mediante un calendario escolar de eventos dirigidos a un público concreto (todo el colegio, roles, casas o año académico).

## ADDED Requirements

### Requirement: Crear eventos
El sistema DEBE (MUST) permitir a los roles autorizados crear un evento con título, descripción, tipo, fecha y hora de inicio, fecha y hora de fin, y lugar. (RF-EVT-01, HU-EVT-01.1, HU-EVT-01.2)

#### Scenario: Profesor crea un evento académico
- **WHEN** un usuario del grupo `profesor` envía el formulario con título, tipo "académico", inicio, fin, lugar y público válido
- **THEN** el sistema guarda el evento
- **AND** el evento aparece en el calendario de los usuarios de su público

#### Scenario: Faltan datos obligatorios
- **WHEN** un usuario autorizado envía el formulario sin título, sin inicio o sin fin
- **THEN** el sistema NO DEBE (MUST NOT) guardar el evento y muestra el error en el campo correspondiente

### Requirement: Validar el rango de fechas del evento
El sistema DEBE (MUST) rechazar un evento cuya fecha y hora de fin sea anterior a la de inicio. (RF-EVT-01, criterio de aceptación de EP-EVT-01)

#### Scenario: Fin anterior al inicio
- **WHEN** un usuario autorizado crea o edita un evento con fin anterior al inicio
- **THEN** el sistema rechaza el formulario con el mensaje "La fecha de fin no puede ser anterior a la de inicio"
- **AND** el evento no se guarda ni se modifica

#### Scenario: Fin igual al inicio
- **WHEN** un usuario autorizado crea un evento cuyo fin es igual a su inicio
- **THEN** el sistema guarda el evento

### Requirement: Tipos de evento
El sistema DEBE (MUST) clasificar cada evento en uno de estos tipos: académico, ceremonia, deportivo, social e institucional, y NO DEBE (MUST NOT) aceptar otro valor. (RF-EVT-03)

#### Scenario: Tipo válido
- **WHEN** un usuario autorizado elige el tipo "social"
- **THEN** el evento se guarda con el tipo "social"

#### Scenario: Tipo no permitido
- **WHEN** se envía un evento con un tipo que no está en la lista
- **THEN** el sistema rechaza el formulario

### Requirement: Público del evento
El sistema DEBE (MUST) dirigir cada evento a un público formado por uno o varios de estos alcances: todo el colegio, uno o varios roles, una o varias casas, o un año académico; y un usuario DEBE (MUST) ver un evento solo si pertenece a alguno de sus alcances. (RF-EVT-02, HU-EVT-01.2, HU-EVT-01.3)

> **Dependencia abierta — Perfiles y permisos** (módulo 2, rama `feature/estudiantes-profesores`): el alcance "año académico" necesita el año académico de cada estudiante en su perfil (DEP-EVT-02). El requisito queda abierto hasta que ese módulo lo entregue.

#### Scenario: Evento solo para Gryffindor
- **WHEN** el Director publica un evento dirigido solo a la casa Gryffindor
- **THEN** un estudiante de Gryffindor ve el evento en su calendario
- **AND** un estudiante de Slytherin no ve el evento en su calendario ni puede abrir su detalle (recibe 404)

#### Scenario: Evento para todo el colegio
- **WHEN** el Director publica un evento dirigido a todo el colegio
- **THEN** todos los usuarios autenticados ven el evento

#### Scenario: Evento dirigido a un rol
- **WHEN** se publica un evento dirigido al rol `profesor`
- **THEN** los usuarios del grupo `profesor` lo ven
- **AND** los usuarios del grupo `estudiante` no lo ven

#### Scenario: Evento sin público
- **WHEN** un usuario autorizado intenta guardar un evento sin ningún alcance de público
- **THEN** el sistema rechaza el formulario

#### Scenario: Evento para un año académico
- **WHEN** el Director publica un evento dirigido a los estudiantes de quinto año
- **THEN** solo los estudiantes cuyo perfil indica quinto año ven el evento

### Requirement: Alcance de creación según el rol
El sistema DEBE (MUST) limitar el público que cada rol puede elegir al crear un evento: `director` y `subdirector` cualquier público; `profesor` solo eventos académicos para sus estudiantes; `jefe_casa` solo eventos para su casa; los demás roles NO DEBEN (MUST NOT) crear eventos. (RF-EVT-01, RF-EVT-02, §3, HU-EVT-01.1, HU-EVT-01.2)

> **Dependencia abierta — Perfiles y permisos** (módulo 2, rama `feature/estudiantes-profesores`): "su casa" necesita la casa asignada a cada jefe de casa (DEP-EVT-01) y "sus estudiantes" necesita la relación profesor–estudiante (DEP-EVT-03). El requisito queda abierto hasta que ese módulo lo entregue.

#### Scenario: Profesor intenta crear un evento para todo el colegio
- **WHEN** un usuario del grupo `profesor` envía un evento con público "todo el colegio"
- **THEN** el sistema rechaza la operación con 403
- **AND** el evento no se guarda

#### Scenario: Jefe de casa crea un evento para otra casa
- **WHEN** el jefe de casa de Hufflepuff envía un evento dirigido a Ravenclaw
- **THEN** el sistema rechaza la operación con 403

#### Scenario: Estudiante intenta crear un evento
- **WHEN** un usuario del grupo `estudiante` accede a la creación de eventos
- **THEN** el sistema responde 403

### Requirement: Vistas de calendario
El sistema DEBE (MUST) mostrar al usuario el calendario en vista de mes y en vista de lista, únicamente con los eventos de su público, ordenados por fecha de inicio. (RF-EVT-04, HU-EVT-01.3)

#### Scenario: Vista de mes
- **WHEN** un estudiante abre el calendario en vista de mes
- **THEN** el sistema muestra en cada día los eventos de su público que ocurren ese día

#### Scenario: Vista de lista
- **WHEN** un usuario abre el calendario en vista de lista
- **THEN** el sistema muestra los eventos de su público ordenados por fecha de inicio ascendente

#### Scenario: Calendario en móvil
- **WHEN** un usuario abre el calendario desde un dispositivo móvil
- **THEN** el calendario es legible y navegable sin desplazamiento horizontal (RNF-EVT-06)

### Requirement: Filtrar el calendario
El sistema DEBE (MUST) permitir filtrar el calendario por tipo de evento y por casa, sin mostrar nunca eventos fuera del público del usuario. (RF-EVT-05, HU-EVT-01.4)

#### Scenario: Filtro por tipo
- **WHEN** un usuario filtra el calendario por el tipo "deportivo"
- **THEN** el sistema muestra solo los eventos deportivos de su público

#### Scenario: Filtro por casa no amplía la visibilidad
- **WHEN** un estudiante de Slytherin filtra por la casa Gryffindor
- **THEN** el sistema no muestra eventos dirigidos solo a Gryffindor

### Requirement: Editar y cancelar eventos
El sistema DEBE (MUST) permitir al autor de un evento, al `director` y al `subdirector` editarlo o cancelarlo; un evento cancelado DEBE (MUST) seguir visible en el calendario marcado como "Cancelado" y NO DEBE (MUST NOT) borrarse. (RF-EVT-06, HU-EVT-01.5)

#### Scenario: Director cancela un evento
- **WHEN** el Director cancela un evento
- **THEN** el evento sigue apareciendo en el calendario de su público con la marca "Cancelado"

#### Scenario: Usuario sin permiso intenta editar
- **WHEN** un profesor que no es el autor intenta editar o cancelar el evento de otro profesor
- **THEN** el sistema responde 403 y el evento no cambia

### Requirement: Próximos eventos en el dashboard
El sistema DEBE (MUST) mostrar en el dashboard de cada usuario como máximo los 5 próximos eventos de su público, ordenados por fecha de inicio, sin incluir eventos ya terminados. (RF-EVT-08, criterio de aceptación de EP-EVT-01)

#### Scenario: Más de 5 eventos futuros
- **WHEN** un usuario tiene 8 eventos futuros en su público
- **THEN** el dashboard muestra solo los 5 más cercanos

#### Scenario: Eventos pasados
- **WHEN** un evento ya terminó
- **THEN** no aparece entre los próximos eventos del dashboard
