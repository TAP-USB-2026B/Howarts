## Purpose

Mantener el catálogo de materiales bibliográficos de Hogwarts (libros, manuscritos, investigaciones) y sus ejemplares, con búsqueda accesible a todos los usuarios autenticados y gestión reservada al Bibliotecario.

## ADDED Requirements

### Requirement: Consultar el catálogo (cualquier usuario autenticado)
El sistema DEBE (MUST) permitir a cualquier usuario autenticado consultar el catálogo de materiales con búsqueda por título, autor o género. (RF-BIB-01; RF-BIB-07; HU-BIB-01.1)

#### Scenario: Búsqueda por título
- **WHEN** un estudiante escribe "pociones" en el buscador del catálogo
- **THEN** el sistema muestra todos los materiales cuyo título contenga "pociones" con su disponibilidad

#### Scenario: Material sin ejemplares disponibles
- **WHEN** un usuario busca un material cuyos ejemplares están todos prestados
- **THEN** el catálogo lo muestra con estado "sin ejemplares disponibles" y opción de reservar

#### Scenario: Material de sección restringida en búsqueda
- **WHEN** un estudiante busca y encuentra un material de la sección restringida
- **THEN** el material aparece en los resultados marcado como "Sección Restringida" y con la indicación de que requiere autorización

### Requirement: Gestionar materiales (Bibliotecario)
El sistema DEBE (MUST) permitir solo al Bibliotecario crear, editar materiales y agregar ejemplares. (HU-BIB-01.2)

#### Scenario: Bibliotecario crea nuevo material
- **WHEN** el Bibliotecario registra un nuevo libro con título, autor, año y género
- **THEN** el material aparece en el catálogo

#### Scenario: Intento de eliminación con préstamos activos
- **WHEN** el Bibliotecario intenta eliminar un material que tiene ejemplares con préstamos activos
- **THEN** el sistema rechaza la operación e indica cuántos préstamos activos existen

#### Scenario: Rol no-Bibliotecario intenta crear material
- **WHEN** un usuario del grupo `estudiante` intenta POST a la URL de creación de materiales
- **THEN** el sistema responde 403
