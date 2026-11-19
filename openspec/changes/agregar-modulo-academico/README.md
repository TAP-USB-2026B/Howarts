# agregar-modulo-academico

Especificaciones OpenSpec del **módulo 3: Gestión académica**. Este es el paso 3 del módulo. Los requerimientos, las épicas/HU y los issues están en [`Context/modulos/academico/`](../../../Context/modulos/academico/README.md).

Orden de lectura (flujo `spec-driven` de OpenSpec):

1. [proposal.md](proposal.md): por qué se hace el cambio, qué incluye y qué capacidades crea.
2. Specs, una por capacidad (requisitos con escenarios WHEN/THEN):
   - [academico/materias](specs/academico/materias/spec.md): catálogo de materias obligatorias y optativas del plan de siete años.
   - [academico/cursos-docentes](specs/academico/cursos-docentes/spec.md): cursos por materia, año y periodo, docente responsable y matrícula.
   - [academico/horarios](specs/academico/horarios/spec.md): bloques de clase, validación de choques y horario consolidado.
   - [academico/asistencia](specs/academico/asistencia/spec.md): sesiones de clase, estados, porcentaje y correcciones auditadas.
   - [academico/calificaciones](specs/academico/calificaciones/spec.md): actividades, escala S–T, publicación y nota final inmutable.
   - [academico/plan-siete-anios](specs/academico/plan-siete-anios/spec.md): historial académico, promoción de año y seguimiento.
   - [academico/control-acceso](specs/academico/control-acceso/spec.md): matriz de permisos, aislamiento de datos ajenos y trazabilidad.
3. [design.md](design.md): cómo se implementa (decisiones, riesgos y **dependencias abiertas** con el módulo 2).
4. [tasks.md](tasks.md): lista de tareas en trece grupos. El grupo 12 tiene las tareas abiertas que dependen de *Estudiantes y profesores*.

Validar: `openspec validate agregar-modulo-academico --strict`
