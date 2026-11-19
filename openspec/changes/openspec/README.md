# openspec — Portal público y casas

Especificaciones OpenSpec del **módulo 1: Portal público y casas**. Los requerimientos, las historias de usuario y los issues están en [`portal-publico-casas/portal-publico-casas/`](../../../portal-publico-casas/portal-publico-casas/README.md).

Orden de lectura (flujo `spec-driven` de OpenSpec):

1. [proposal.md](proposal.md): por qué se hace el cambio, qué incluye y qué capacidades crea.
2. Specs, una por capacidad (requisitos con escenarios WHEN/THEN):
   - [portal-publico-casas/landing-y-navegacion](specs/portal-publico-casas/landing-y-navegacion/spec.md)
   - [portal-publico-casas/secciones-institucionales](specs/portal-publico-casas/secciones-institucionales/spec.md)
   - [portal-publico-casas/casas](specs/portal-publico-casas/casas/spec.md)
   - [portal-publico-casas/interfaz-y-contenido](specs/portal-publico-casas/interfaz-y-contenido/spec.md)
3. [design.md](design.md): cómo se organiza técnicamente el módulo y qué componentes no aplican.
4. [tasks.md](tasks.md): tareas derivadas de los issues ISS-PC-01 a ISS-PC-05.

Validar: `openspec validate openspec --strict`
