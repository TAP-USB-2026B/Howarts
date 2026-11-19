## Purpose

Permitir que el docente responsable defina las actividades evaluativas de su curso, califique a sus estudiantes en escala numérica traducida a la escala mágica S–T, publique las notas cuando estén listas y cierre una nota final ponderada que no se pueda alterar sin dejar rastro.

## ADDED Requirements

### Requirement: Actividades evaluativas del curso
El sistema DEBE (MUST) permitir al docente responsable del curso crear actividades evaluativas con nombre, tipo (teórica o práctica), fecha y peso porcentual. Ningún otro profesor DEBE (MUST NOT) poder crearlas en ese curso. (RF-ACA-14; RNF-ACA-01; HU-ACA-05.1)

#### Scenario: Creación de una actividad práctica
- **WHEN** el docente responsable crea en su curso de Pociones una actividad práctica con peso del 30 %
- **THEN** la actividad queda registrada y disponible para calificar

#### Scenario: Profesor ajeno al curso
- **WHEN** un profesor intenta crear una actividad en un curso del que no es docente responsable
- **THEN** el sistema responde 403

### Requirement: Suma de pesos limitada al 100 %
El sistema NO DEBE (MUST NOT) permitir que la suma de los pesos de las actividades de un curso exceda el 100 %. (RF-ACA-15; HU-ACA-05.1)

#### Scenario: Peso que excede el total
- **WHEN** el docente intenta crear una actividad del 20 % cuando las actividades existentes ya suman el 90 %
- **THEN** el sistema rechaza la operación e indica el peso disponible

#### Scenario: Peso incompleto al cerrar
- **WHEN** el docente intenta cerrar la nota final de un curso cuyas actividades suman menos del 100 %
- **THEN** el sistema advierte que falta peso por asignar antes de permitir el cierre

### Requirement: Calificación numérica de 0 a 100
El sistema DEBE (MUST) aceptar calificaciones numéricas entre 0 y 100 para cada estudiante en cada actividad, y NO DEBE (MUST NOT) aceptar valores fuera de ese rango. (RF-ACA-16; HU-ACA-05.2)

#### Scenario: Nota válida
- **WHEN** el docente registra 88 para un estudiante en una actividad
- **THEN** el sistema guarda la calificación

#### Scenario: Nota fuera de rango
- **WHEN** el docente intenta registrar 120 o un valor negativo
- **THEN** el sistema rechaza la operación con un error de validación

### Requirement: Conversión única a la escala mágica
El sistema DEBE (MUST) traducir toda calificación numérica a la escala mágica con un único punto de conversión: S (95–100), EE (85–94), A (70–84), I (60–69), D (40–59) y T (0–39). La misma conversión DEBE (MUST) usarse en vistas, boletines y exportaciones. (RF-ACA-16; RNF-ACA-02; HU-ACA-05.2)

#### Scenario: Equivalencias de la escala
- **WHEN** se convierten las notas 97, 90, 75, 65, 50 y 20
- **THEN** el sistema devuelve S, EE, A, I, D y T respectivamente

#### Scenario: Límites de la escala
- **WHEN** se convierten las notas 95, 85, 70, 60 y 40
- **THEN** el sistema devuelve S, EE, A, I y D respectivamente, sin ambigüedad en los límites

### Requirement: Guardado de la lista de notas en una sola operación
El sistema DEBE (MUST) guardar las calificaciones de toda la lista de clase de una actividad en una sola operación, sin una consulta de escritura por estudiante. (RNF-ACA-09; HU-ACA-05.2)

#### Scenario: Calificación masiva
- **WHEN** el docente guarda las notas de una actividad para 40 estudiantes
- **THEN** el sistema persiste las 40 calificaciones en una operación por lotes

### Requirement: Publicación de calificaciones
El sistema NO DEBE (MUST NOT) mostrar al estudiante una calificación que no ha sido publicada. Al publicar, el sistema DEBE (MUST) invocar el punto de integración de notificaciones. (RF-ACA-19, RF-ACA-24; HU-ACA-05.3)

#### Scenario: Nota sin publicar
- **WHEN** el docente registra una nota y no la publica, y el estudiante abre sus calificaciones
- **THEN** la actividad aparece como pendiente de publicación y no muestra la nota

#### Scenario: Publicación de la actividad
- **WHEN** el docente publica las calificaciones de una actividad
- **THEN** los estudiantes del curso ven su nota y su equivalente en escala mágica
- **AND** el sistema invoca el punto de integración de notificaciones

### Requirement: Nota final como promedio ponderado
El sistema DEBE (MUST) calcular la nota final del curso como el promedio ponderado de las calificaciones de las actividades según su peso, expresarla en escala mágica y marcar como aprobado el resultado A o superior. (RF-ACA-17; RNF-ACA-04; HU-ACA-05.4)

#### Scenario: Cálculo del promedio ponderado
- **WHEN** un estudiante tiene 90 en una actividad del 40 % y 70 en una actividad del 60 %
- **THEN** el sistema calcula una nota final de 78 y la expresa como A
- **AND** marca la materia como aprobada

#### Scenario: Resultado no aprobado
- **WHEN** la nota final de un estudiante equivale a I, D o T
- **THEN** el sistema marca la materia como no aprobada

#### Scenario: Actividad sin calificar
- **WHEN** el docente intenta cerrar la nota final y hay estudiantes sin calificar en alguna actividad
- **THEN** el sistema advierte qué estudiantes están sin calificar antes de permitir el cierre

### Requirement: Nota final inmutable tras el cierre
El sistema NO DEBE (MUST NOT) permitir editar ni borrar una nota final cerrada. Toda corrección DEBE (MUST) registrarse como una anotación con el valor anterior, el nuevo valor, el motivo, el autor y la fecha. (RF-ACA-18; RNF-ACA-03, RNF-ACA-05; HU-ACA-05.4)

#### Scenario: Intento de edición directa
- **WHEN** el docente intenta modificar una nota final ya cerrada
- **THEN** el sistema rechaza la edición y ofrece registrar una corrección

#### Scenario: Corrección registrada
- **WHEN** el docente registra una corrección de la nota final con su motivo
- **THEN** el sistema guarda la anotación con el valor anterior, el nuevo valor, el autor y la fecha
- **AND** el boletín del estudiante muestra el valor vigente y la existencia de la corrección

### Requirement: El estudiante consulta solo sus propias calificaciones
El sistema DEBE (MUST) permitir al estudiante consultar sus calificaciones publicadas por actividad y su nota final por materia, y NO DEBE (MUST NOT) darle acceso a las calificaciones de otros estudiantes. (RF-ACA-19; RNF-ACA-01; HU-ACA-05.5)

#### Scenario: Boletín propio
- **WHEN** un estudiante abre "Calificaciones"
- **THEN** ve sus materias con la nota numérica y su equivalente mágico

#### Scenario: Boletín ajeno
- **WHEN** un estudiante solicita el boletín de otro estudiante
- **THEN** el sistema responde 403
