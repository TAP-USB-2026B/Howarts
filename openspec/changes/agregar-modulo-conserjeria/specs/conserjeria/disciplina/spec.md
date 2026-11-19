# Especificación OpenSpec: disciplina

## Purpose

Registrar y resolver reportes disciplinarios sin exponerlos a usuarios ajenos, aplicar la autoridad según gravedad y mantener evidencia de sanción y cumplimiento.

## ADDED Requirements

### Requirement: Catálogo y creación de reporte
Dirección DEBE mantener tipos de falta con gravedad leve, grave o muy grave. Los roles Profesor, Jefe de Casa, Prefecto, Conserje y Dirección DEBEN poder registrar reportes sobre estudiantes existentes con tipo activo, descripción, fecha y lugar. (RF-DIS-01, RF-DIS-02)

#### Scenario: Reporte válido
- **WHEN** un rol reportante registra un estudiante, tipo activo, fecha, lugar y descripción
- **THEN** el sistema crea un reporte en estado registrado con el actor como reportante

#### Scenario: Tipo inactivo
- **WHEN** el actor selecciona un tipo de falta inactivo
- **THEN** el sistema rechaza el reporte

#### Scenario: Inactivar tipo histórico
- **WHEN** Dirección inactiva un tipo utilizado por reportes anteriores
- **THEN** el tipo deja de aparecer en reportes nuevos y los antiguos conservan su referencia

### Requirement: Revisar reporte con motivo
Jefe de Casa o Dirección DEBE aceptar o desestimar un reporte registrado con motivo obligatorio. La decisión es terminal. (RF-DIS-03)

#### Scenario: Aceptar reporte
- **WHEN** revisor autorizado acepta con motivo
- **THEN** el reporte queda aceptado y conserva revisor, fecha y motivo

#### Scenario: Desestimar reporte
- **WHEN** revisor autorizado desestima con motivo
- **THEN** el reporte queda desestimado y no recibe sanción

#### Scenario: Decisión repetida
- **WHEN** alguien intenta revisar un reporte ya aceptado/desestimado
- **THEN** el sistema rechaza el cambio y conserva la decisión original

### Requirement: Asignar sanción por gravedad
Solo un reporte aceptado PUEDE recibir una sanción. Tipos: amonestación, detención, descuento de puntos y suspensión. Faltas leves las sanciona Jefe de Casa o Dirección; graves y muy graves solo Dirección. (RF-DIS-04)

#### Scenario: Sancionar falta grave
- **WHEN** Jefe de Casa intenta sancionar reporte grave/muy grave
- **THEN** el sistema deniega la acción

#### Scenario: Sancionar reporte no aceptado
- **WHEN** se intenta sancionar reporte registrado/desestimado
- **THEN** el sistema rechaza la operación

### Requirement: Aplicar descuento de puntos
Si la sanción aceptada incluye puntos, el sistema DEBE solicitar una sola vez al módulo Puntos el descuento autorizado. (RF-DIS-05)

#### Scenario: Descuento aceptado
- **WHEN** una sanción de puntos se registra
- **THEN** Puntos recibe un identificador idempotente ligado al reporte y la cantidad

> **Dependencia abierta — Puntos:** contrato transaccional e idempotente pendiente de integración.

### Requirement: Registrar cumplimiento e historial
Jefe de Casa o Dirección DEBE registrar pendiente/cumplida para una sanción. El sistema DEBE conservar reportes y sanciones y mostrar el historial solo a roles autorizados. (RF-DIS-06, RF-DIS-07)

#### Scenario: Cumplir sanción
- **WHEN** actor autorizado marca sanción pendiente como cumplida
- **THEN** el sistema guarda estado, responsable y fecha, sin eliminar el registro

### Requirement: Consulta propia y relación con incidencia
Estudiante DEBE consultar solo los reportes y sanciones asociados a su identidad. Conserje o Dirección PUEDE vincular reporte con incidencia de daño. (RF-DIS-08, RF-DIS-09)

#### Scenario: Estudiante consulta reporte propio
- **WHEN** estudiante abre su historial
- **THEN** ve reportes y sanciones propios sin capacidad de editar

#### Scenario: Acceso a reporte ajeno
- **WHEN** estudiante solicita por URL un reporte de otra persona
- **THEN** el sistema deniega el acceso sin revelar datos

### Requirement: Notificar decisión
Al aceptar un reporte o asignar sanción, el sistema DEBE notificar al estudiante y al Jefe de Casa asignado. (RF-DIS-10)

#### Scenario: Aceptación
- **WHEN** Jefe de Casa o Dirección acepta un reporte
- **THEN** estudiante y Jefe de Casa correspondiente reciben aviso sin diagnóstico de otros reportes

#### Scenario: Sanción asignada
- **WHEN** se asigna una sanción válida
- **THEN** estudiante y Jefe de Casa reciben aviso de la decisión

> **Dependencias abiertas — Estudiantes/Permisos/Notificaciones:** la relación estudiante-casa y la asignación del Jefe determinan destinatarios y alcance; el canal lo brinda Notificaciones.
