# Tasks de implementación — TIMO

Tasks derivadas de `requerimentsTIM.md`, `epicasHistoriasUsuarioTIM.md` y `issuesTIM.md`.

## Fase 0 — Resolver decisiones y dependencias

- [ ] Confirmar entidades y contratos disponibles en Estudiantes/Profesores y Gestión académica.
- [ ] Definir política de redondeo del puntaje ponderado y precisión almacenada.
- [ ] Definir flujo de revisión: quién revisa y si publicación es individual o por lote.
- [ ] Definir roles que pueden registrar inscripciones por terceros y corregir resultados publicados.
- [ ] Definir fórmulas de promedios y ranking por casa.

## Fase 1 — Modelo y persistencia

- [ ] Modelar tipos de examen y convocatorias TIMO.
- [ ] Modelar materias de convocatoria con pesos, nota mínima y requisitos previos.
- [ ] Modelar inscripciones con estados e integridad única estudiante/convocatoria/materia.
- [ ] Modelar resultados con puntajes, nota, estado, publicación, evaluador y observaciones.
- [ ] Modelar habilitación por asignatura avanzada.
- [ ] Modelar historial de estados y auditoría con actor, fecha y valores anterior/nuevo.
- [ ] Añadir índices para año, estudiante, materia y estado.
- [ ] Crear y revisar migraciones reproducibles y reversibles cuando sea viable.

## Fase 2 — Convocatorias y configuración

- [ ] Crear servicio para crear convocatoria en `BORRADOR`.
- [ ] Implementar configuración de año, fechas, materias, pesos, nota mínima y prerrequisitos.
- [ ] Validar rango y suma de pesos igual a 100%.
- [ ] Implementar transiciones de estado autorizadas.
- [ ] Bloquear cambios silenciosos después de publicar.
- [ ] Implementar formularios, vistas, navegación y mensajes para administración.
- [ ] Registrar auditoría de creación, edición y cambio de estado.

## Fase 3 — Inscripción

- [ ] Implementar validación de perfil activo y quinto año.
- [ ] Validar convocatoria abierta y vigencia de fechas.
- [ ] Validar que la materia pertenece a la convocatoria.
- [ ] Implementar evaluación de prerrequisitos desde datos persistidos.
- [ ] Prevenir duplicados mediante validación de dominio y restricción de BD.
- [ ] Implementar inscripción propia y asistida por usuario autorizado.
- [ ] Implementar estados y motivos de cancelación/anulación.
- [ ] Presentar errores específicos y registrar auditoría.
- [ ] Probar casos válidos, inválidos, duplicados y concurrencia de inscripción.

## Fase 4 — Evaluación y publicación

- [ ] Implementar consulta de inscritos restringida por asignación profesor–materia.
- [ ] Proteger lista, detalle y endpoints contra acceso por URL directa.
- [ ] Implementar formulario para puntaje teórico, práctico y observaciones.
- [ ] Validar rango 0–100 y completitud.
- [ ] Implementar servicio único de pesos, puntaje final, conversión y estado de aprobación.
- [ ] Añadir pruebas de límites de las seis notas y de la nota mínima configurable.
- [ ] Implementar estado/revisión previa del resultado.
- [ ] Permitir publicación solo a Director, Subdirector o superusuario.
- [ ] Bloquear publicación incompleta y modificaciones normales posteriores.
- [ ] Auditar registro, revisión, publicación y cualquier corrección autorizada.

## Fase 5 — Ver, historial y habilitación

- [ ] Mantener inscripciones publicadas en el listado.
- [ ] Cambiar la acción visible de `Evaluar` a `Ver` tras publicar.
- [ ] Renderizar puntajes, nota, observaciones y estado en modo solo lectura.
- [ ] Asegurar que peticiones POST/manuales no puedan alterar resultados publicados.
- [ ] Implementar historial individual filtrado por el usuario autenticado.
- [ ] Filtrar resultados no publicados para que no se presenten como oficiales.
- [ ] Configurar nota mínima TIMO por asignatura avanzada.
- [ ] Calcular estados `HABILITADO`, `NO_HABILITADO`, `PENDIENTE` desde resultados publicados.
- [ ] Exponer consulta de habilitación a Gestión académica y ÉXTASIS.

## Fase 6 — Reportes y certificado opcional

- [ ] Implementar filtros de informes por estudiante, curso, año, materia y casa.
- [ ] Calcular promedios, distribución de notas, ranking, habilitación y evolución histórica.
- [ ] Validar permisos y fuente de datos persistida.
- [ ] Implementar certificado digital vinculado a resultado publicado, si se prioriza.
- [ ] Registrar emisiones y evitar modificación del resultado fuente.

## Fase 7 — Seguridad, calidad y entrega

- [ ] Reutilizar login/logout y grupos/permisos Django existentes.
- [ ] Verificar permisos en servicios, vistas y consultas de objetos.
- [ ] Crear pruebas `SimpleTestCase` para cálculos y reglas puras.
- [ ] Crear pruebas `TestCase` para inscripción, estados, permisos, publicación e historial.
- [ ] Probar que estudiantes no acceden a datos ajenos ni a resultados no publicados.
- [ ] Probar auditoría completa y protección de registros.
- [ ] Ejecutar pruebas y migraciones en base limpia y base con datos existentes.
- [ ] Integrar vistas responsive y accesibles al dashboard por rol.
- [ ] Documentar configuración y adjuntar evidencia local al PR `[exámenes] ...`.

## Definition of Done

- Requisitos Must implementados y cubiertos por pruebas.
- Permisos se validan en backend.
- Inscripciones y resultados conservan trazabilidad.
- Publicación es controlada; `Ver` es no editable.
- Integración de materias/docentes e habilitación está conectada a servicios académicos.
- Migraciones reproducibles; no se usan datos ficticios en producción.
