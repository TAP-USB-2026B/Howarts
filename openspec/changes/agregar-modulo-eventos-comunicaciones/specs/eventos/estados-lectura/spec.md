## Purpose

Permite saber qué se leyó y qué falta por leer: estado leído/no leído de cada lechuza por destinatario, contador de no leídas, confirmaciones de lectura para el remitente y registro de anuncios vistos.

## ADDED Requirements

### Requirement: Estado de lectura por destinatario
El sistema DEBE (MUST) guardar para cada destinatario de una lechuza un estado leído o no leído, independiente del de los demás destinatarios; una lechuza recibida empieza como no leída y DEBE (MUST) marcarse como leída, con fecha y hora, cuando el destinatario la abre. (RF-EVT-21, criterio de aceptación de EP-EVT-05)

#### Scenario: Abrir una lechuza
- **WHEN** un destinatario abre una lechuza no leída
- **THEN** su copia queda marcada como leída con la fecha y hora de apertura

#### Scenario: Estados independientes
- **WHEN** una lechuza enviada a una casa es abierta por un solo estudiante
- **THEN** solo la copia de ese estudiante queda leída y las demás siguen como no leídas

#### Scenario: Reabrir una lechuza leída
- **WHEN** un destinatario abre de nuevo una lechuza que ya estaba leída
- **THEN** la fecha y hora de la primera lectura no cambian

### Requirement: Contador de lechuzas no leídas
El sistema DEBE (MUST) mostrar en la barra superior de todas las páginas privadas el número de lechuzas no leídas y no archivadas del usuario, calculado en una sola consulta a la base de datos. (RF-EVT-22, HU-EVT-05.1, criterios de aceptación de EP-EVT-05)

#### Scenario: El contador baja al abrir
- **WHEN** un usuario con 3 lechuzas no leídas abre una de ellas
- **THEN** la barra superior muestra 2

#### Scenario: Sin lechuzas pendientes
- **WHEN** el usuario no tiene lechuzas no leídas
- **THEN** la barra superior no muestra el número (o muestra 0 sin resaltar)

#### Scenario: Una sola consulta
- **WHEN** se renderiza cualquier página privada
- **THEN** el cálculo del contador ejecuta exactamente una consulta, sin importar cuántas lechuzas tenga el usuario

### Requirement: Confirmación de lectura para el remitente
El sistema DEBE (MUST) mostrar al remitente, en el detalle de una lechuza enviada, cuántos destinatarios la leyeron sobre el total; y, cuando la lechuza tiene un único destinatario, la fecha y hora en que la leyó. (RF-EVT-23, HU-EVT-05.2)

#### Scenario: Comunicado a todo el colegio
- **WHEN** el Director abre el detalle de un comunicado enviado a todo el colegio
- **THEN** ve "leída por N de M destinatarios"

#### Scenario: Envío a una persona
- **WHEN** un profesor abre una lechuza que envió a un solo estudiante y este ya la leyó
- **THEN** ve la fecha y hora de lectura

#### Scenario: Solo el remitente ve las confirmaciones
- **WHEN** un destinatario abre la lechuza
- **THEN** no ve el estado de lectura de los demás destinatarios

### Requirement: Marcar como no leída
El sistema DEBE (MUST) permitir al destinatario marcar una lechuza leída como no leída; la lechuza vuelve a contar en el contador de no leídas. (RF-EVT-24, HU-EVT-05.3)

#### Scenario: Marcar como no leída
- **WHEN** un usuario marca como no leída una lechuza que ya había abierto
- **THEN** la lechuza aparece como no leída en su bandeja
- **AND** el contador de la barra superior aumenta en 1

### Requirement: Registro de anuncios vistos
El sistema DEBE (MUST) registrar, por usuario y anuncio, la fecha y hora en que el usuario vio el anuncio por primera vez, y distinguir en el dashboard los anuncios vigentes aún no vistos. (RF-EVT-25)

#### Scenario: Ver un anuncio
- **WHEN** un usuario abre por primera vez un anuncio vigente
- **THEN** el sistema registra la fecha y hora de esa primera lectura
- **AND** el anuncio deja de mostrarse como nuevo para ese usuario
