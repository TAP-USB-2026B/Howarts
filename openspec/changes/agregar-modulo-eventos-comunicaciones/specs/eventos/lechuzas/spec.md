## Purpose

Ofrece al colegio un canal interno de mensajes (Owl Post): envío de lechuzas a personas y a grupos, bandejas de entrada, enviados y archivadas, búsqueda, respuesta y envío automático desde otros módulos.

## ADDED Requirements

### Requirement: Enviar lechuzas a personas
El sistema DEBE (MUST) permitir a cualquier usuario autenticado enviar una lechuza con asunto, mensaje y tipo a una o varias personas; el sistema NO DEBE (MUST NOT) enviar una lechuza sin destinatarios o sin asunto. (RF-EVT-13, HU-EVT-04.1, criterio de aceptación de EP-EVT-04)

#### Scenario: Estudiante escribe a un profesor
- **WHEN** un estudiante envía una lechuza con asunto, mensaje y tipo "académica" a un profesor
- **THEN** la lechuza aparece en la bandeja de entrada del profesor como no leída
- **AND** aparece en la bandeja de enviados del estudiante

#### Scenario: Lechuza sin destinatarios
- **WHEN** un usuario envía una lechuza sin ningún destinatario
- **THEN** el sistema rechaza el envío y muestra el error

#### Scenario: Lechuza sin asunto
- **WHEN** un usuario envía una lechuza con el asunto vacío
- **THEN** el sistema rechaza el envío y muestra el error

### Requirement: Tipos de lechuza
El sistema DEBE (MUST) clasificar cada lechuza en uno de estos tipos: académica, administrativa, familiar, biblioteca y disciplina, y NO DEBE (MUST NOT) aceptar otro valor. (RF-EVT-15)

#### Scenario: Tipo no permitido
- **WHEN** se envía una lechuza con un tipo fuera de la lista
- **THEN** el sistema rechaza el envío

#### Scenario: Lechuza familiar
- **WHEN** personal del colegio envía a un estudiante una lechuza de tipo "familiar"
- **THEN** el sistema la entrega como cualquier otra lechuza (las familias no tienen usuario en el sistema; el tipo se usa para mensajes del colegio al estudiante sobre asuntos familiares)

### Requirement: Enviar lechuzas a grupos
El sistema DEBE (MUST) permitir a los roles autorizados enviar una lechuza a un grupo (rol, casa o todo el colegio), y cada miembro del grupo DEBE (MUST) recibir su propia copia con su propio estado; los grupos permitidos por rol son: `director` y `subdirector` roles, casas y todo el colegio; `profesor` sus estudiantes; `jefe_casa` su casa; los demás roles solo personas. (RF-EVT-14, §3, HU-EVT-04.2, criterio de aceptación de EP-EVT-04)

> **Dependencia abierta — Perfiles y permisos** (módulo 2, rama `feature/estudiantes-profesores`): "su casa" necesita la casa asignada a cada jefe de casa (DEP-EVT-01) y "sus estudiantes" necesita la relación profesor–estudiante (DEP-EVT-03). El requisito queda abierto hasta que ese módulo lo entregue.

#### Scenario: Jefe de casa escribe a su casa
- **WHEN** el jefe de casa de Gryffindor envía una lechuza a la casa Gryffindor
- **THEN** cada estudiante de Gryffindor recibe una copia no leída en su bandeja de entrada
- **AND** ningún estudiante de otra casa la recibe

#### Scenario: Profesor escribe a sus estudiantes
- **WHEN** un profesor envía una lechuza a sus estudiantes
- **THEN** cada estudiante relacionado con ese profesor recibe una copia no leída
- **AND** ningún otro estudiante la recibe

#### Scenario: Estudiante intenta escribir a una casa
- **WHEN** un estudiante intenta enviar una lechuza a una casa o a todo el colegio
- **THEN** el sistema responde 403 y no se crea ninguna copia

#### Scenario: Envío a todo el colegio
- **WHEN** el Director envía una lechuza a todo el colegio (unos 1.250 estudiantes más el personal)
- **THEN** el sistema crea todas las copias en una sola operación masiva, sin una consulta por destinatario (RNF-EVT-03)

### Requirement: Bandejas de entrada, enviados y archivadas
El sistema DEBE (MUST) ofrecer a cada usuario una bandeja de entrada con sus lechuzas recibidas no archivadas, una bandeja de enviados y una vista de archivadas, ordenadas de la más reciente a la más antigua. (RF-EVT-16, HU-EVT-04.3)

#### Scenario: Ver bandeja de entrada
- **WHEN** un usuario abre su bandeja de entrada
- **THEN** ve solo las lechuzas de las que es destinatario y no ha archivado, con remitente, asunto, tipo, fecha y estado de lectura

#### Scenario: Ver enviados
- **WHEN** un usuario abre su bandeja de enviados
- **THEN** ve solo las lechuzas que él envió, con sus destinatarios

### Requirement: Archivar lechuzas
El sistema DEBE (MUST) permitir archivar y desarchivar lechuzas recibidas; archivar NO DEBE (MUST NOT) borrar la lechuza ni afectar la copia de otros destinatarios. (RF-EVT-17, HU-EVT-04.4, criterio de aceptación de EP-EVT-04)

#### Scenario: Archivar
- **WHEN** un usuario archiva una lechuza
- **THEN** la lechuza sale de la bandeja de entrada
- **AND** sigue disponible en "Archivadas"

#### Scenario: Desarchivar
- **WHEN** un usuario desarchiva una lechuza desde "Archivadas"
- **THEN** la lechuza vuelve a la bandeja de entrada

### Requirement: Buscar lechuzas
El sistema DEBE (MUST) permitir buscar entre las lechuzas propias (recibidas, enviadas y archivadas) por texto del asunto o mensaje, remitente, tipo y rango de fechas, combinando los filtros. (RF-EVT-18, HU-EVT-04.5)

#### Scenario: Buscar por remitente y texto
- **WHEN** un usuario busca el texto "préstamo" con remitente "Madam Pince"
- **THEN** el sistema muestra solo sus lechuzas de ese remitente que contienen ese texto

#### Scenario: La búsqueda no expone lechuzas ajenas
- **WHEN** un usuario busca un texto que solo aparece en lechuzas de otras personas
- **THEN** el sistema no devuelve resultados

### Requirement: Responder lechuzas
El sistema DEBE (MUST) permitir al destinatario responder una lechuza; la respuesta se envía al remitente original, queda enlazada a la lechuza original. (RF-EVT-19)

#### Scenario: Responder
- **WHEN** un profesor responde una lechuza de un estudiante
- **THEN** el estudiante recibe la respuesta en su bandeja de entrada
- **AND** la respuesta muestra la lechuza a la que contesta

### Requirement: Lechuzas inmutables
El sistema NO DEBE (MUST NOT) permitir editar ni borrar el asunto, el mensaje, el tipo o los destinatarios de una lechuza ya enviada. (RNF-EVT-01)

#### Scenario: Intento de editar
- **WHEN** el remitente intenta modificar una lechuza enviada
- **THEN** el sistema no ofrece esa acción y una petición directa recibe 403 o 405

### Requirement: Lechuzas automáticas desde otros módulos
El sistema DEBE (MUST) ofrecer a otros módulos una función documentada que reciba remitente, destinatarios (personas o grupo), tipo, asunto y mensaje, aplique las mismas validaciones que un envío manual y marque la lechuza como automática. (RF-EVT-20, HU-EVT-04.6, criterio de aceptación de EP-EVT-04, §8)

#### Scenario: Préstamo vencido
- **WHEN** el módulo de Biblioteca invoca la función con tipo "biblioteca" para un estudiante con un préstamo vencido
- **THEN** el estudiante recibe la lechuza en su bandeja de entrada marcada como automática

#### Scenario: Datos inválidos desde otro módulo
- **WHEN** otro módulo invoca la función sin asunto o sin destinatarios
- **THEN** la función rechaza el envío con un error y no crea ninguna copia

#### Scenario: Contrato documentado
- **WHEN** un desarrollador de otro módulo consulta el README del módulo
- **THEN** encuentra la firma de la función, sus parámetros y un ejemplo de uso
