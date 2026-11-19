## Purpose

Mantener el catálogo de asignaturas de Hogwarts —las siete obligatorias de Primer a Quinto Año y las cinco optativas disponibles desde Tercer Año— como base del plan de estudios de siete años, sin perder el historial de las materias que dejan de impartirse.

## ADDED Requirements

### Requirement: Catálogo de materias del plan de estudios
El sistema DEBE (MUST) mantener un catálogo de materias con nombre único, tipo (obligatoria u optativa), descripción y el rango de años del plan en que se imparte. (RF-ACA-01, RF-ACA-02; EP-ACA-01)

#### Scenario: Consulta del plan de siete años
- **WHEN** un estudiante abre la página del plan de estudios
- **THEN** el sistema muestra las siete materias obligatorias de Primer a Quinto Año (Transformaciones, Encantamientos, Pociones, Herbología, Historia de la Magia, Astronomía y Defensa Contra las Artes Oscuras)
- **AND** muestra las cinco optativas (Aritmancia, Runas Antiguas, Estudios Muggles, Adivinación y Cuidado de Criaturas Mágicas) marcadas como disponibles desde Tercer Año

#### Scenario: Materia duplicada
- **WHEN** el Subdirector intenta crear una materia con un nombre que ya existe
- **THEN** el sistema rechaza la operación e indica que la materia ya está registrada

### Requirement: Creación y edición de materias restringida a la administración
El sistema DEBE (MUST) permitir crear y editar materias únicamente al Director y al Subdirector. Ningún otro rol DEBE (MUST NOT) poder hacerlo. (RF-ACA-03; §3 Roles y permisos; HU-ACA-01.1)

#### Scenario: Subdirector crea una materia
- **WHEN** el Subdirector registra una materia obligatoria con sus años del plan
- **THEN** la materia queda disponible para abrir cursos en el periodo vigente

#### Scenario: Profesor intenta crear una materia
- **WHEN** un usuario del grupo `profesor` intenta crear una materia
- **THEN** el sistema responde 403

### Requirement: Año mínimo de las materias optativas
El sistema NO DEBE (MUST NOT) registrar una materia optativa cuyo año de inicio sea anterior al Tercer Año. (RF-ACA-02; HU-ACA-01.1)

#### Scenario: Optativa desde Primer Año rechazada
- **WHEN** el Subdirector intenta crear una optativa con año de inicio 1
- **THEN** el sistema rechaza la operación e indica que las optativas están disponibles desde Tercer Año

### Requirement: Desactivación de materias sin pérdida de historial
El sistema DEBE (MUST) permitir desactivar una materia y NO DEBE (MUST NOT) permitir borrar una materia que tenga cursos o notas históricas. (RF-ACA-03; RNF-ACA-05; HU-ACA-01.2)

#### Scenario: Materia con historial
- **WHEN** el Subdirector intenta borrar una materia que tiene cursos de periodos anteriores
- **THEN** el sistema rechaza el borrado y ofrece desactivarla

#### Scenario: Materia desactivada fuera de la oferta
- **WHEN** una materia está desactivada y el Subdirector abre el formulario de creación de cursos
- **THEN** la materia no aparece entre las opciones disponibles
- **AND** los historiales académicos que la contienen la siguen mostrando
