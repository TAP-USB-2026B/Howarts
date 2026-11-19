## Purpose

Garantizar que cada rol de Hogwarts acceda y ejecute solo las operaciones que le corresponden dentro del módulo de biblioteca.

## ADDED Requirements

### Requirement: Acceso solo con sesión iniciada
El sistema DEBE (MUST) exigir sesión iniciada en todas las páginas del módulo de biblioteca; un visitante anónimo DEBE (MUST) ser redirigido al login. (RNF-BIB-05)

#### Scenario: Visitante anónimo accede al catálogo
- **WHEN** un usuario sin sesión abre la URL del catálogo
- **THEN** el sistema lo redirige a la página de login

### Requirement: Préstamos y devoluciones exclusivos del Bibliotecario
El sistema NO DEBE (MUST NOT) permitir a ningún rol distinto de `bibliotecario` registrar préstamos, devoluciones ni marcar multas como pagadas. (RNF-BIB-01; RNF-BIB-04)

#### Scenario: Estudiante intenta registrar préstamo
- **WHEN** un usuario del grupo `estudiante` envía una petición POST al endpoint de préstamo
- **THEN** el sistema responde 403

#### Scenario: Profesor intenta marcar multa como pagada
- **WHEN** un usuario del grupo `profesor` envía una petición POST para pagar una multa
- **THEN** el sistema responde 403

### Requirement: Gestión del catálogo exclusiva del Bibliotecario
El sistema NO DEBE (MUST NOT) permitir a usuarios distintos del `bibliotecario` crear, editar ni dar de baja materiales del catálogo. (HU-BIB-01.2)

#### Scenario: Director intenta crear material
- **WHEN** un usuario del grupo `director` intenta POST a la URL de creación de materiales
- **THEN** el sistema responde 403

### Requirement: Revisión de solicitudes restringida a roles académicos
El sistema DEBE (MUST) permitir solo a `profesor`, `subdirector` y `director` aprobar o rechazar solicitudes de acceso a la sección restringida. (RF-BIB-08; RNF-BIB-04)

#### Scenario: Bibliotecario intenta aprobar una solicitud
- **WHEN** el Bibliotecario intenta resolver una solicitud de acceso restringido
- **THEN** el sistema responde 403

### Requirement: Trazabilidad completa de operaciones
El sistema DEBE (MUST) registrar en cada préstamo, devolución, multa y autorización el usuario responsable, la fecha y el estado resultante. (RNF-BIB-06)

#### Scenario: Log de devolución con multa
- **WHEN** el Bibliotecario registra la devolución tardía de un ejemplar
- **THEN** el préstamo queda con `fecha_devolucion` y la multa registrada con `fecha_generada` y el monto calculado
