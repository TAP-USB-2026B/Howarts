## Purpose

Garantizar que cada rol de Hogwarts vea y haga solo lo que le corresponde dentro de la enfermería, que los datos clínicos nunca lleguen a quien no debe y que cada registro clínico conserve su autor y sus fechas.

## ADDED Requirements

### Requirement: Acceso solo con sesión iniciada
El sistema DEBE (MUST) exigir sesión iniciada en todas las páginas del módulo de enfermería; un visitante anónimo DEBE (MUST) ser redirigido al login. (§3 Roles y permisos)

#### Scenario: Visitante anónimo
- **WHEN** un usuario sin sesión abre cualquier página de la enfermería
- **THEN** el sistema lo redirige a la página de login

### Requirement: Matriz de permisos por rol
El sistema DEBE (MUST) aplicar los permisos de la sección 3 usando los grupos existentes, sin crear roles nuevos: `enfermero` gestiona todo el módulo; `director` consulta historias, atenciones y reportes sin editar registros clínicos; `subdirector` consulta solo reportes agregados; `jefe_casa` ve incapacidades vigentes y hospitalizaciones de su casa sin diagnóstico; `profesor` ve incapacidades vigentes de sus estudiantes sin diagnóstico; `estudiante` ve su historia, pide y cancela sus citas y ve sus incapacidades. Cualquier otro grupo (`prefecto`, `bibliotecario`, `conserje`) NO DEBE (MUST NOT) tener acceso a nada médico. El alcance "de su casa" y "de sus estudiantes" se especifica en `enfermeria/incapacidades` y `enfermeria/atencion-hospitalizacion`, donde queda abierto por dependencia del módulo 2. (§3; RNF-ENF-01)

#### Scenario: Rol sin acceso
- **WHEN** un usuario del grupo `prefecto`, `bibliotecario` o `conserje` abre una página de la enfermería
- **THEN** el sistema responde 403

#### Scenario: Director no edita registros clínicos
- **WHEN** el Director intenta registrar o corregir una atención, una cita, una hospitalización o una incapacidad
- **THEN** el sistema responde 403

#### Scenario: Subdirector no ve historias individuales
- **WHEN** el Subdirector intenta abrir la historia médica de un estudiante
- **THEN** el sistema responde 403

#### Scenario: Menú del Enfermero
- **WHEN** un usuario del grupo `enfermero` inicia sesión
- **THEN** el menú lateral lleva a las páginas reales de Enfermería, Citas médicas y Reportes

### Requirement: Privacidad validada en el servidor
El sistema NO DEBE (MUST NOT) incluir diagnóstico, síntomas ni tratamiento en ninguna respuesta (página, lista, reporte o exportación) dirigida a un rol sin permiso clínico; el filtrado DEBE (MUST) hacerse en el servidor y no solo ocultando campos en la plantilla. (RNF-ENF-01)

#### Scenario: Respuesta a un profesor
- **WHEN** un profesor consulta las incapacidades vigentes
- **THEN** el HTML recibido no contiene diagnóstico, síntomas ni tratamiento, ni siquiera como campos ocultos

#### Scenario: Acceso directo por URL
- **WHEN** un jefe de casa escribe directamente la URL del detalle de una atención
- **THEN** el sistema responde 403 sin datos clínicos

### Requirement: Trazabilidad de los registros clínicos
El sistema DEBE (MUST) guardar, en cada atención, hospitalización, entrega de medicamento e incapacidad, el usuario autor, la fecha de creación y la fecha de última modificación, asignados automáticamente por el sistema. (RNF-ENF-02)

#### Scenario: Registro de una incapacidad
- **WHEN** el Enfermero emite una incapacidad
- **THEN** el registro guarda al Enfermero como autor y la fecha de creación sin que él las escriba

#### Scenario: Modificación posterior
- **WHEN** se modifica una hospitalización (por ejemplo, al darle de alta)
- **THEN** su fecha de última modificación se actualiza y el autor original se conserva
