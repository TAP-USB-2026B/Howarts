# agregar-modulo-quidditch

Especificaciones OpenSpec del **módulo 7: Quidditch y actividades deportivas**. Este es el paso 3 del módulo. Los requerimientos y las épicas/HU están en [`Context/modulos/quidditch/`](../../../Context/modulos/quidditch/README.md).

Orden de lectura (flujo `spec-driven` de OpenSpec):

1. [proposal.md](proposal.md): por qué se hace el cambio, qué incluye y qué capacidades crea.
2. Specs, una por capacidad (requisitos con escenarios WHEN/THEN):
   - [quidditch/equipos-plantilla](specs/quidditch/equipos-plantilla/spec.md)
   - [quidditch/entrenamientos](specs/quidditch/entrenamientos/spec.md)
   - [quidditch/partidos](specs/quidditch/partidos/spec.md)
   - [quidditch/estadisticas](specs/quidditch/estadisticas/spec.md)
   - [quidditch/copa-quidditch](specs/quidditch/copa-quidditch/spec.md)
   - [quidditch/control-acceso](specs/quidditch/control-acceso/spec.md)
3. [design.md](design.md): cómo se implementa (decisiones, riesgos y **dependencias abiertas** con el módulo 2).
4. [tasks.md](tasks.md): lista de tareas. El grupo 12 tiene las tareas abiertas que dependen de *Estudiantes y permisos*.

Validar: `openspec validate agregar-modulo-quidditch --strict`
