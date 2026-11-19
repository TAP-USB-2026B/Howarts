# Especificación OpenSpec: instalaciones del castillo

## Purpose

Mantener el catálogo de espacios, informar su estado real y ofrecer una consulta que Eventos pueda consumir para validar disponibilidad.

## ADDED Requirements

### Requirement: Registrar instalación
El sistema DEBE permitir a Director y Subdirector registrar instalación con nombre, tipo, ubicación y capacidad. DEBE preservar identidad y relaciones históricas al editar o desactivar. (RF-INS-01, RF-INS-02)

#### Scenario: Registro válido
- **WHEN** un usuario de Dirección envía nombre, tipo, ubicación y capacidad válidos
- **THEN** el sistema crea la instalación y la muestra en el catálogo

#### Scenario: Desactivación con historial
- **WHEN** Dirección desactiva una instalación con incidencias o tareas previas
- **THEN** la instalación queda inactiva y las relaciones e historial siguen consultables por roles autorizados

### Requirement: Buscar y consultar instalaciones
El sistema DEBE permitir a los usuarios consultar instalaciones y filtrar por nombre, tipo, ubicación y estado. (RF-INS-03)

#### Scenario: Filtro combinado
- **WHEN** el usuario aplica criterios de nombre, tipo, ubicación o estado
- **THEN** el resultado contiene solo instalaciones que cumplen los criterios

### Requirement: Cambiar estado con motivo
El sistema DEBE permitir a Conserje, Director y Subdirector cambiar el estado entre disponible, en mantenimiento y cerrada, registrando motivo. (RF-INS-04)

#### Scenario: Motivo requerido
- **WHEN** un actor autorizado cambia estado sin motivo
- **THEN** el sistema rechaza el cambio y conserva el estado anterior

#### Scenario: Actor sin autorización
- **WHEN** un estudiante intenta cambiar el estado
- **THEN** el sistema deniega la operación y no altera la instalación

### Requirement: Cierre temporal y reapertura estimada
Dirección DEBE poder cerrar temporalmente un espacio y registrar una fecha estimada de reapertura. La fecha estimada NO DEBE convertir por sí sola el espacio en disponible. (RF-INS-05)

#### Scenario: Consultar reapertura
- **WHEN** una instalación cerrada tiene fecha de reapertura estimada
- **THEN** la consulta muestra esa fecha y mantiene la instalación no disponible hasta un cambio autorizado

### Requirement: Historial de mantenimiento
El sistema DEBE mostrar tareas de mantenimiento completadas vinculadas a una instalación, incluyendo responsable, fecha y observaciones. (RF-INS-06)

#### Scenario: Consultar historial
- **WHEN** Conserje o Dirección abre el historial de una instalación
- **THEN** se muestran las tareas completadas y no se borran al desactivar el espacio

### Requirement: Consulta de disponibilidad
El sistema DEBE ofrecer a otros módulos una consulta de disponibilidad para una instalación y un momento. Instalación inactiva, cerrada o en mantenimiento se considera no disponible. (RF-INS-07)

#### Scenario: Espacio restringido
- **WHEN** Eventos consulta un espacio cerrado o en mantenimiento
- **THEN** la respuesta es no disponible

#### Scenario: Espacio operativo
- **WHEN** Eventos consulta un espacio activo en estado disponible
- **THEN** la respuesta es disponible salvo que exista una regla temporal de mantenimiento vigente

> **Dependencia abierta — Eventos:** el contrato de consumo debe acordarse con el módulo de Eventos antes de integración. La programación de eventos/reservas queda fuera de esta capacidad.
