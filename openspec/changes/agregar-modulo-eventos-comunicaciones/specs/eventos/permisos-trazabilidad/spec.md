## Purpose

Garantiza que cada rol haga solo lo que le corresponde en eventos, anuncios y lechuzas, que toda acción quede registrada con su autor, y define el contrato de servicios que el módulo ofrece al resto de SIG-Hogwarts.

## ADDED Requirements

### Requirement: Matriz de permisos por rol
El sistema DEBE (MUST) aplicar la siguiente matriz usando los grupos existentes de `ROLE_DATA`, sin crear un sistema de roles nuevo: `director` y `subdirector` gestionan cualquier evento, publican a todo el colegio y envían lechuzas a personas, roles, casas y todo el colegio; `profesor` crea eventos académicos, publica y envía a sus estudiantes y a personas; `jefe_casa` crea eventos, publica y envía a su casa y a personas; `prefecto`, `bibliotecario`, `conserje`, `enfermero` y `estudiante` consultan eventos y anuncios de su público y envían lechuzas solo a personas. La matriz DEBE (MUST) estar definida en un único lugar del módulo. (§3, HU-EVT-06.2, criterio de aceptación de EP-EVT-06)

> **Dependencia abierta — Perfiles y permisos** (módulo 2, rama `feature/estudiantes-profesores`): las reglas "su casa" del jefe de casa y "sus estudiantes" del profesor necesitan la casa asignada a cada jefe de casa (DEP-EVT-01) y la relación profesor–estudiante (DEP-EVT-03). El requisito queda abierto hasta que ese módulo lo entregue.

#### Scenario: Acción no permitida
- **WHEN** un usuario intenta una acción que la matriz no concede a su rol
- **THEN** el sistema responde 403 y no modifica ningún dato

#### Scenario: Cambio de la matriz
- **WHEN** el líder del proyecto cambia un permiso
- **THEN** basta con modificar la matriz en un único lugar para que todas las vistas lo apliquen

### Requirement: Acceso autenticado y validación en el servidor
El sistema DEBE (MUST) exigir sesión iniciada en todas las vistas privadas del módulo y validar los permisos en el servidor, no solo ocultando botones en las plantillas. (§3, RNF-EVT-02)

#### Scenario: Usuario anónimo
- **WHEN** un usuario sin sesión abre el calendario, los anuncios internos o las lechuzas
- **THEN** el sistema lo redirige al login

#### Scenario: Petición directa sin permiso
- **WHEN** un estudiante envía directamente la petición de creación de un evento
- **THEN** el sistema responde 403 aunque la plantilla no muestre el botón

### Requirement: Privacidad de las lechuzas
El sistema NO DEBE (MUST NOT) mostrar a un usuario lechuzas de las que no es remitente ni destinatario; el intento de abrir una lechuza ajena DEBE (MUST) responder 404 (o 403) sin revelar su contenido. (RNF-EVT-02)

#### Scenario: Abrir la lechuza de otro
- **WHEN** un estudiante cambia el identificador en la URL para abrir una lechuza de otro usuario
- **THEN** el sistema responde 404 y no muestra asunto, remitente ni mensaje

#### Scenario: El Director tampoco lee lechuzas ajenas
- **WHEN** el Director intenta abrir una lechuza entre dos estudiantes
- **THEN** el sistema responde 404

### Requirement: Autoría y fechas registradas
El sistema DEBE (MUST) guardar en cada evento, anuncio y lechuza su autor, su fecha de creación y sus destinatarios o público, y DEBE (MUST) mostrar al Director quién creó un evento o anuncio y cuándo. (RNF-EVT-01, HU-EVT-06.1)

#### Scenario: Director consulta la autoría
- **WHEN** el Director abre el detalle de un evento o anuncio
- **THEN** ve el nombre del autor y la fecha y hora de creación

#### Scenario: Fechas con zona horaria
- **WHEN** se guarda cualquier fecha del módulo
- **THEN** se almacena con zona horaria y se muestra en la hora configurada para el colegio (RNF-EVT-07)

### Requirement: Contrato de servicios para otros módulos
El sistema DEBE (MUST) ofrecer a los demás módulos, documentado en el README del módulo, un contrato mínimo para: consultar los eventos visibles para un usuario en un rango de fechas; crear un evento desde otro módulo (por ejemplo, un partido de Quidditch como evento "deportivo"); enviar una lechuza automática; y contar las lechuzas no leídas de un usuario. (§8, RF-EVT-20)

#### Scenario: Consultar eventos visibles
- **WHEN** el módulo 12 (Dashboard) pide los eventos visibles para un usuario entre dos fechas
- **THEN** recibe solo los eventos del público de ese usuario en ese rango, ordenados por inicio

#### Scenario: Crear un evento desde Quidditch
- **WHEN** el módulo 7 registra un partido mediante el contrato con tipo "deportivo"
- **THEN** el evento aparece en el calendario de su público con el autor indicado

#### Scenario: Contar no leídas desde otro módulo
- **WHEN** otro módulo pide el número de lechuzas no leídas de un usuario
- **THEN** recibe el mismo valor que muestra la barra superior

### Requirement: Pruebas automáticas de permisos y reglas
El módulo DEBE (MUST) incluir pruebas automáticas que cubran cada acción no permitida de la matriz (respuesta 403), la regla de público y los estados de lectura, y el PR DEBE (MUST) incluir las migraciones y un comando o migración aparte con datos de ejemplo. (RNF-EVT-04, RNF-EVT-05, criterio de aceptación de EP-EVT-06)

#### Scenario: Ejecutar la batería de pruebas
- **WHEN** se ejecutan las pruebas del módulo
- **THEN** existe al menos una prueba por cada acción denegada de la matriz y todas pasan

#### Scenario: Datos de ejemplo
- **WHEN** un desarrollador ejecuta el comando de datos de ejemplo del módulo
- **THEN** se crean eventos, una ceremonia, anuncios y lechuzas de muestra sin duplicarse al repetirlo
