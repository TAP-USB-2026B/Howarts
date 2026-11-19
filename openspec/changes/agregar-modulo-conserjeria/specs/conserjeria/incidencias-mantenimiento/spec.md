# Especificación OpenSpec: incidencias y mantenimiento

## Purpose

Registrar problemas de instalaciones, organizar su resolución y mantener una cadena verificable de tareas preventivas y correctivas.

## ADDED Requirements

### Requirement: Crear y consultar incidencia
Cualquier usuario autenticado DEBE poder reportar instalación afectada, descripción y urgencia percibida. El reportante y fecha se asignan desde la sesión/sistema. (RF-INC-01, RF-INC-07)

#### Scenario: Reporte de un usuario
- **WHEN** el usuario envía una instalación, descripción y urgencia válidas
- **THEN** el sistema crea incidencia abierta asociada al reportante

#### Scenario: Consulta propia
- **WHEN** un reportante consulta incidencias sin rol gestor
- **THEN** solo recibe las incidencias que él reportó

### Requirement: Priorizar y filtrar incidencias
Conserje y Dirección DEBEN poder ajustar prioridad a baja, media, alta o urgente, y filtrar el listado por estado, prioridad, instalación y fecha. (RF-INC-02, RF-INC-08)

#### Scenario: Prioridad operativa
- **WHEN** el Conserje cambia prioridad de una incidencia abierta
- **THEN** el sistema conserva la urgencia percibida y guarda la prioridad operativa elegida

#### Scenario: Filtros
- **WHEN** un gestor combina filtros permitidos
- **THEN** el resultado respeta cada filtro y la autorización del actor

### Requirement: Crear tareas correctivas y preventivas
Conserje DEBE poder asignar una tarea vinculada a incidencia o planificar mantenimiento preventivo sin incidencia. Toda tarea DEBE tener instalación y responsable. (RF-INC-03, RF-INC-06)

#### Scenario: Tarea desde incidencia
- **WHEN** se asigna una reparación desde una incidencia
- **THEN** la instalación de la tarea coincide con la de la incidencia

#### Scenario: Tarea preventiva
- **WHEN** Conserje programa mantenimiento sin incidencia
- **THEN** la tarea queda vinculada directamente a una instalación y responsable

### Requirement: Actualizar tarea
La tarea DEBE permitir estados pendiente, en curso y completada con observaciones. Completar requiere responsable y observación. (RF-INC-04)

#### Scenario: Completar con datos
- **WHEN** Conserje completa tarea con responsable y observaciones
- **THEN** se guarda estado completado y fecha de finalización

#### Scenario: Completar sin observación
- **WHEN** Conserje intenta completar sin observación
- **THEN** el sistema rechaza la transición y conserva el estado previo

### Requirement: Cerrar incidencia sin reapertura
Conserje DEBE cerrar incidencia indicando observación final. Cerrada es estado terminal. (RF-INC-05)

#### Scenario: Cierre válido
- **WHEN** Conserje cierra incidencia con observación
- **THEN** estado pasa a cerrada y el registro conserva fecha y nota final

#### Scenario: Incidencia cerrada
- **WHEN** alguien intenta reabrir una incidencia cerrada
- **THEN** el sistema deniega la transición; un problema nuevo requiere otro reporte

### Requirement: Sincronizar disponibilidad
Una tarea marcada como afectante DEBE informar la instalación como no disponible mientras quede trabajo afectante pendiente; al completar la última tarea afectante se puede restablecer. (RF-INC-09)

#### Scenario: Trabajo activo
- **WHEN** una tarea que afecta disponibilidad pasa a pendiente/en curso
- **THEN** la instalación se informa en mantenimiento

#### Scenario: Varias tareas activas
- **WHEN** se completa una de varias tareas que afectan la misma instalación
- **THEN** la instalación continúa no disponible hasta que todas estén completadas

### Requirement: Notificar cambio de estado
Cada cambio válido del estado de una incidencia DEBE producir un aviso al reportante por el servicio de Notificaciones. Cambios de prioridad por sí solos no cuentan como cambio de estado. (RF-INC-10)

#### Scenario: Cambio de estado
- **WHEN** una incidencia pasa de abierta a en atención o a cerrada
- **THEN** el reportante recibe un aviso relacionado con esa incidencia

> **Dependencia abierta — Eventos/Notificaciones:** integrar contratos existentes cuando las ramas correspondientes estén disponibles; no se define canal alternativo dentro de esta spec.
