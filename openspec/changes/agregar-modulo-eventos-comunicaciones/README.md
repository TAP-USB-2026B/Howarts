# 3. Especificaciones — Módulo 10: Eventos, ceremonias y comunicaciones

Cambio OpenSpec `agregar-modulo-eventos-comunicaciones`. Se leen en este orden:

| Paso | Archivo | Qué contiene |
|---|---|---|
| 1 | [proposal.md](proposal.md) | Por qué y qué cambia; capacidades nuevas e impacto. |
| 2 | [specs/](specs/eventos/) | Qué debe hacer el sistema: requisitos (DEBE / MUST) con escenarios WHEN/THEN. |
| 3 | [design.md](design.md) | Cómo se construye: decisiones, dependencias abiertas, riesgos y plan de migración. |
| 4 | [tasks.md](tasks.md) | Lista de tareas de implementación (el grupo 9 queda abierto). |

Specs del módulo:

- [eventos/calendario](specs/eventos/calendario/spec.md)
- [eventos/ceremonias](specs/eventos/ceremonias/spec.md)
- [eventos/anuncios](specs/eventos/anuncios/spec.md)
- [eventos/lechuzas](specs/eventos/lechuzas/spec.md)
- [eventos/estados-lectura](specs/eventos/estados-lectura/spec.md)
- [eventos/permisos-trazabilidad](specs/eventos/permisos-trazabilidad/spec.md)

Requerimientos y épicas de origen: [Context/modulos/eventos-comunicaciones/](../../../Context/modulos/eventos-comunicaciones/README.md).

Validar: `openspec validate agregar-modulo-eventos-comunicaciones --strict`
