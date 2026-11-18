# agregar-modulo-enfermeria

Especificaciones OpenSpec del **módulo 8: Enfermería y atención médica**. Este es el paso 3 del módulo. Los requerimientos y las épicas/HU están en [`Context/modulos/enfermeria/`](../../../Context/modulos/enfermeria/README.md).

Orden de lectura (flujo `spec-driven` de OpenSpec):

1. [proposal.md](proposal.md): por qué se hace el cambio, qué incluye y qué capacidades crea.
2. Specs, una por capacidad (requisitos con escenarios WHEN/THEN):
   - [enfermeria/historia-medica](specs/enfermeria/historia-medica/spec.md)
   - [enfermeria/citas](specs/enfermeria/citas/spec.md)
   - [enfermeria/atencion-hospitalizacion](specs/enfermeria/atencion-hospitalizacion/spec.md)
   - [enfermeria/medicamentos](specs/enfermeria/medicamentos/spec.md)
   - [enfermeria/incapacidades](specs/enfermeria/incapacidades/spec.md)
   - [enfermeria/reportes-auditoria](specs/enfermeria/reportes-auditoria/spec.md)
   - [enfermeria/control-acceso](specs/enfermeria/control-acceso/spec.md)
3. [design.md](design.md): cómo se implementa (decisiones, riesgos y **dependencias abiertas** con el módulo 2).
4. [tasks.md](tasks.md): lista de tareas. El grupo 13 tiene las tareas abiertas que dependen de *Estudiantes y permisos*.

Validar: `openspec validate agregar-modulo-enfermeria --strict`
