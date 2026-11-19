# agregar-modulo-conserjeria

Especificaciones OpenSpec del **módulo 9: Conserjería, instalaciones y disciplina**. Paso 3 del análisis. Los requerimientos y las épicas/HU están en [`Context/modulos/conserjeria/`](../../../Context/modulos/conserjeria/README.md).

Orden del flujo spec-driven:

1. [proposal.md](proposal.md): motivo, alcance y capacidades nuevas.
2. Specs con requisitos y escenarios WHEN/THEN:
   - [conserjeria/instalaciones](specs/conserjeria/instalaciones/spec.md)
   - [conserjeria/incidencias-mantenimiento](specs/conserjeria/incidencias-mantenimiento/spec.md)
   - [conserjeria/disciplina](specs/conserjeria/disciplina/spec.md)
   - [conserjeria/control-acceso](specs/conserjeria/control-acceso/spec.md)
3. [design.md](design.md): decisiones de arquitectura, integración y dependencias abiertas.
4. [tasks.md](tasks.md): tareas estimadas para una futura implementación.

Validar en el entorno que tenga OpenSpec instalado: `openspec validate agregar-modulo-conserjeria --strict`.
