## Purpose

Controlar el inventario de medicamentos y pociones de la enfermería y saber qué se entregó, a quién y en qué atención, avisando a tiempo cuando un producto está por agotarse.

## ADDED Requirements

### Requirement: Catálogo de medicamentos y pociones
El sistema DEBE (MUST) permitir al Enfermero crear, editar y consultar medicamentos y pociones con nombre, descripción, unidad, stock y stock mínimo. Solo el Enfermero DEBE (MUST) poder modificar el catálogo. (RF-ENF-11; HU-ENF-04.1)

#### Scenario: Alta de una poción
- **WHEN** el Enfermero registra "Poción crecehuesos" con unidad "frasco", stock 10 y stock mínimo 3
- **THEN** la poción aparece en el catálogo con esos valores

#### Scenario: Stock inicial negativo
- **WHEN** el Enfermero intenta guardar un medicamento con stock o stock mínimo negativo
- **THEN** el sistema rechaza el registro

#### Scenario: Otro rol intenta modificar el catálogo
- **WHEN** un usuario que no es Enfermero intenta crear o editar un medicamento
- **THEN** el sistema responde 403

### Requirement: Entrega de medicamentos en una atención
El sistema DEBE (MUST) permitir registrar, dentro de una atención, la entrega de uno o varios medicamentos con su cantidad. Cada entrega DEBE (MUST) quedar ligada a una atención y descontar automáticamente la cantidad del stock. (RF-ENF-12; HU-ENF-04.2)

#### Scenario: Entrega con stock suficiente
- **WHEN** el Enfermero entrega 2 frascos de "Poción crecehuesos" (stock 10) en una atención
- **THEN** la entrega queda registrada en esa atención
- **AND** el stock pasa a 8

#### Scenario: Entrega sin atención
- **WHEN** se intenta registrar una entrega que no pertenece a ninguna atención
- **THEN** el sistema rechaza la entrega

### Requirement: Stock nunca negativo
El sistema NO DEBE (MUST NOT) permitir entregar una cantidad mayor al stock disponible; el stock nunca DEBE (MUST) quedar negativo, incluso si dos entregas se registran al mismo tiempo. (RF-ENF-12; EP-ENF-04)

#### Scenario: Cantidad mayor al stock
- **WHEN** el Enfermero intenta entregar 5 unidades de un medicamento con stock 3
- **THEN** el sistema rechaza la entrega, informa el stock disponible y el stock sigue en 3

#### Scenario: Entregas simultáneas
- **WHEN** dos entregas simultáneas suman más que el stock disponible
- **THEN** solo se registran las que caben en el stock y el stock final no es negativo

### Requirement: Alerta de stock bajo
El sistema DEBE (MUST) avisar cuando el stock de un medicamento queda igual o por debajo de su stock mínimo, y el aviso DEBE (MUST) aparecer en el dashboard del Enfermero. (RF-ENF-13; HU-ENF-04.3)

#### Scenario: Entrega que deja el stock en el mínimo
- **WHEN** una entrega deja "Poción crecehuesos" con stock 3 y stock mínimo 3
- **THEN** el dashboard del Enfermero muestra una alerta de stock bajo para esa poción

#### Scenario: Reposición
- **WHEN** el Enfermero aumenta el stock por encima del mínimo
- **THEN** la alerta deja de mostrarse
