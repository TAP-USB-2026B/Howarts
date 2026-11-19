## Purpose

Registrar y gestionar las multas generadas automáticamente cuando un ejemplar es devuelto después de la fecha de vencimiento.

## ADDED Requirements

### Requirement: Multa generada automáticamente al devolver con retraso
El sistema DEBE (MUST) calcular y registrar automáticamente una multa al momento de la devolución cuando la fecha de devolución supere la fecha de vencimiento del préstamo. El cálculo DEBE (MUST) basarse en los días de retraso multiplicados por una tarifa diaria definida en la configuración. (RF-BIB-05; RNF-BIB-03)

#### Scenario: Devolución con 3 días de retraso
- **WHEN** el Bibliotecario registra la devolución de un préstamo con 3 días de retraso y la tarifa diaria es 5
- **THEN** se genera una multa de 15 unidades asociada al préstamo

#### Scenario: Devolución en tiempo
- **WHEN** el Bibliotecario registra la devolución en la fecha de vencimiento o antes
- **THEN** no se genera multa

### Requirement: Consultar multas propias
El sistema DEBE (MUST) permitir a cualquier usuario autenticado ver sus multas pendientes y pagadas. (HU-BIB-04.1)

#### Scenario: Estudiante con multa pendiente
- **WHEN** un estudiante abre la vista de multas
- **THEN** ve la multa pendiente con días de retraso, monto y el préstamo asociado

### Requirement: Marcar multa como pagada (Bibliotecario)
El sistema DEBE (MUST) permitir solo al Bibliotecario marcar una multa como pagada. (HU-BIB-04.1; RNF-BIB-01)

#### Scenario: Bibliotecario paga multa
- **WHEN** el Bibliotecario marca la multa del estudiante como pagada
- **THEN** la multa cambia a estado "pagada" y el registro queda en el historial
