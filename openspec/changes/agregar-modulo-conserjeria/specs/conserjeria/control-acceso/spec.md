# Especificación OpenSpec: control de acceso, privacidad y trazabilidad

## Purpose

Asegurar que cada rol solo lea o modifique datos permitidos y que los datos disciplinarios mantengan confidencialidad y trazabilidad.

## ADDED Requirements

### Requirement: Requerir sesión y aplicar matriz RBAC
Todas las páginas del módulo DEBEN requerir autenticación. El sistema DEBE aplicar la matriz de `Context/modulos/conserjeria/1-requerimientos.md` usando los grupos existentes y denegar operaciones no autorizadas en servidor. (RNF-CON-01)

#### Scenario: Visitante sin sesión
- **WHEN** un visitante solicita cualquier página privada del módulo
- **THEN** el sistema lo redirige al login

#### Scenario: Rol que intenta escribir sin permiso
- **WHEN** un usuario autenticado envía una acción que su rol no permite
- **THEN** el sistema responde con denegación y no persiste cambios

### Requirement: Filtrar información confidencial en servidor
Los reportes disciplinarios DEBEN ser visibles solo a roles autorizados y al estudiante correspondiente. Jefe de Casa ve exclusivamente su casa asignada. El filtrado ocurre antes de renderizar, exportar o agregar datos. (RNF-CON-02)

#### Scenario: Estudiante consulta sus propios reportes
- **WHEN** el estudiante abre la lista disciplinaria
- **THEN** solo se consultan registros relacionados con su identidad

#### Scenario: Jefe consulta reporte fuera de su casa
- **WHEN** Jefe de Casa solicita reporte de estudiante de otra casa
- **THEN** el sistema deniega acceso y no expone datos en la respuesta

#### Scenario: Inspección de respuesta
- **WHEN** un usuario sin permiso individual accede a listados, conteos o exportaciones
- **THEN** las respuestas no incluyen campos disciplinarios de personas fuera de su alcance

### Requirement: Conservar historial y autoría
La aplicación NO DEBE borrar físicamente instalaciones con relaciones, incidencias, tareas, reportes ni sanciones. Los cambios relevantes DEBEN conservar actor, fecha y estado/motivo conforme a la capacidad. (RNF-CON-03)

#### Scenario: Intento de borrado
- **WHEN** un usuario solicita eliminar un registro histórico
- **THEN** la aplicación lo rechaza; solo permite desactivación o transición permitida

### Requirement: Validar reglas fuera de la interfaz
Transiciones, asociación de instalación/incidencia, responsable de tarea, gravedad/autoridad de sanción y motivo de cierre DEBEN validarse en servicio/modelo además de formulario. (RNF-CON-04)

#### Scenario: Solicitud directa manipulada
- **WHEN** el cliente envía una transición/relación no permitida directamente al endpoint
- **THEN** el servidor rechaza y conserva los datos previos

### Requirement: Mantener interfaz compatible con Hogwarts
Las vistas futuras DEBEN usar el layout compartido del sistema, respetar textos en español, diseño adaptable y patrones visuales existentes. (RNF-CON-05)

#### Scenario: Vista de módulo
- **WHEN** un usuario autorizado navega por una capacidad del módulo
- **THEN** la página mantiene navegación y tema general de Hogwarts y es utilizable en móvil

### Requirement: Integración explícita e idempotente
Las interacciones con Eventos, Puntos y Notificaciones DEBEN tener contratos definidos; reintentar operaciones no debe duplicar reservas ni descuentos. (RNF-CON-06)

#### Scenario: Reintentar descuento
- **WHEN** se reintenta el envío de un mismo descuento aprobado
- **THEN** el módulo Puntos registra como máximo una transacción por identificador de origen

> **Dependencia abierta — Permisos/Estudiantes:** el grupo `jefe_casa` requiere relación canónica con su casa; el estudiante requiere identidad y casa fuente del módulo correspondiente.
