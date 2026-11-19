## Purpose

Permitir a los roles autorizados descargar reportes en CSV con los filtros activos, legibles en Excel.

## ADDED Requirements

### Requirement: Descargar reporte CSV
El sistema DEBE (MUST) exponer `GET /dashboard/reportes/<proveedor>/<reporte>.csv` que devuelva un archivo CSV con los filtros `desde`, `hasta` y `casa` aplicados. (RF-DASH-09; HU-DASH-05.1)

#### Scenario: Director descarga estudiantes por casa
- **WHEN** el Director pide `/dashboard/reportes/estudiantes/por_casa.csv`
- **THEN** recibe 200 con `Content-Type: text/csv` y una fila por casa con su número de estudiantes

#### Scenario: Reporte con filtro de casa
- **WHEN** el Director pide el reporte con `?casa=hufflepuff`
- **THEN** el archivo solo contiene datos de Hufflepuff

### Requirement: Formato compatible con Excel en español
El archivo DEBE (MUST) generarse en UTF-8 con BOM y separador `;`, con nombre `<reporte>_<desde>_<hasta>.csv`.

#### Scenario: Tildes en el archivo
- **WHEN** el reporte contiene la palabra "Préstamos"
- **THEN** al abrirlo en Excel se lee "Préstamos" correctamente

### Requirement: Reportes restringidos al rol
El sistema NO DEBE (MUST NOT) entregar un reporte que no esté declarado para el rol del usuario. (RNF-DASH-02)

#### Scenario: Estudiante pide reporte de préstamos
- **WHEN** un estudiante pide `/dashboard/reportes/biblioteca/prestamos.csv`
- **THEN** el sistema responde 403

#### Scenario: Reporte de módulo no integrado
- **WHEN** el Director pide un reporte cuyo módulo no está instalado
- **THEN** recibe un CSV solo con encabezados y una fila "Sin datos"
