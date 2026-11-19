## Purpose

Entregar los datos de las gráficas del dashboard en un formato JSON listo para Chart.js, respetando el rol y los filtros del usuario.

## ADDED Requirements

### Requirement: Endpoint JSON por gráfica
El sistema DEBE (MUST) exponer `GET /dashboard/api/graficas/<proveedor>/<grafica>/` que devuelva `tipo`, `titulo`, `labels`, `datasets` y `sin_datos`. (RF-DASH-06; HU-DASH-03.1)

#### Scenario: Estudiantes por casa
- **WHEN** el Director pide `/dashboard/api/graficas/estudiantes/por_casa/`
- **THEN** recibe 200 con `labels` = las cuatro casas y `data` con el conteo de estudiantes de cada una

#### Scenario: Gráfica sin datos
- **WHEN** se pide una gráfica cuyo módulo no está instalado
- **THEN** recibe 200 con `sin_datos: true` y listas vacías

#### Scenario: Gráfica inexistente
- **WHEN** se pide `/dashboard/api/graficas/estudiantes/no_existe/`
- **THEN** el sistema responde 404

### Requirement: Colores oficiales de las casas
Las gráficas por casa DEBEN (MUST) usar los colores definidos en la especificación: Gryffindor `#740001`, Hufflepuff `#FFDB00`, Ravenclaw `#0E1A40`, Slytherin `#1A472A`.

#### Scenario: Gráfica de puntos por casa
- **WHEN** se pide la gráfica de puntos por casa
- **THEN** cada barra trae en `backgroundColor` el color de su casa

### Requirement: Gráficas restringidas al rol
El sistema NO DEBE (MUST NOT) entregar una gráfica que no esté declarada para el rol del usuario. (RNF-DASH-02)

#### Scenario: Estudiante pide gráfica de préstamos globales
- **WHEN** un estudiante pide `/dashboard/api/graficas/biblioteca/prestamos_por_mes/`
- **THEN** el sistema responde 403
