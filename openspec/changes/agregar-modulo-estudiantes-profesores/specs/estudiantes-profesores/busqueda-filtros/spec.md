## Purpose

Permitir a los usuarios con rol de gestión buscar rápidamente a un estudiante o profesor por nombre o username, con resultados filtrados según el alcance de su rol.

## ADDED Requirements

### Requirement: Buscar usuarios por nombre o username
El sistema DEBE (MUST) permitir buscar estudiantes y profesores por nombre completo o username, mostrando resultados al escribir al menos 2 caracteres. (RF-ESP-09)

#### Scenario: Búsqueda con resultados
- **WHEN** el Director escribe "harry" en el buscador
- **THEN** el sistema muestra todos los usuarios cuyo nombre, apellido o username contenga "harry"
- **AND** cada resultado muestra nombre, username, casa y rol

#### Scenario: Búsqueda con menos de 2 caracteres
- **WHEN** el Director escribe "h"
- **THEN** el sistema no devuelve resultados y muestra un aviso de longitud mínima

### Requirement: Resultados limitados por rol del buscador
El sistema DEBE (MUST) filtrar los resultados de búsqueda según el alcance del rol del usuario que busca: el Jefe de Casa DEBE (MUST) ver solo estudiantes de su casa; el Director y Subdirector ven todos. (RNF-ESP-02)

#### Scenario: Jefe de Slytherin busca "Harry"
- **WHEN** el Jefe de Slytherin escribe "Harry" en el buscador
- **THEN** solo aparecen estudiantes de Slytherin cuyo nombre coincida con "Harry"
- **AND** los estudiantes de otras casas no aparecen aunque su nombre coincida

### Requirement: Autocompletar con HTMX
El sistema DEBE (MUST) mostrar sugerencias de búsqueda de forma dinámica sin recargar la página, usando HTMX. (RNF-ESP-04)

#### Scenario: Sugerencias en tiempo real
- **WHEN** el Director escribe "mc" en el campo de búsqueda
- **THEN** el sistema muestra las sugerencias en el mismo campo sin recargar la página completa
