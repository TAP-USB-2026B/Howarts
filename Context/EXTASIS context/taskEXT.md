# Tasks de implementación — ÉXTASIS

Tasks derivadas de `requerimentsEXT.md`, `epicasHistoriasUsuarioEXT.md` e `issuesEXT.md`.

## Fase 0 — Decisiones y dependencias

- [ ] Coordinar contrato de consulta de habilitación con TIMO.
- [ ] Aprobar mapeo por materia ÉXTASIS → materia TIMO y nota mínima requerida.
- [ ] Definir precisión y política de redondeo del puntaje final.
- [ ] Definir revisión previa, autoridad y alcance de publicación (por resultado o convocatoria).
- [ ] Definir permisos de cancelación, reasignación y corrección excepcional.
- [ ] Acordar formato/autenticidad de certificados y reglas de reemisión.
- [ ] Definir fórmulas de promedios y criterio de estudiantes próximos a graduarse.
- [ ] Confirmar modelos disponibles de Estudiantes/Profesores y Gestión académica.

## Fase 1 — Integraciones y modelo de datos

- [ ] Crear contrato de servicio TIMO para consultar habilitación publicada por estudiante/materia.
- [ ] Integrar cursos, año académico, materias y asignación profesor–materia existentes.
- [ ] Crear modelo/configuración del tipo de examen ÉXTASIS.
- [ ] Crear modelos de convocatoria y materias asociadas.
- [ ] Crear modelo de requisitos académicos y TIMO asociados a materia ÉXTASIS.
- [ ] Crear modelo de inscripción con unicidad estudiante/convocatoria/materia.
- [ ] Crear modelo de resultado con puntajes, nota, estado, evaluador, observaciones y publicación.
- [ ] Crear modelos de trayectoria profesional y requisitos por materia/nota.
- [ ] Crear modelos de certificados/constancias y auditoría/historial.
- [ ] Agregar índices, restricciones y migraciones reproducibles.

## Fase 2 — Convocatorias y configuración

- [ ] Implementar creación de convocatoria `BORRADOR`.
- [ ] Configurar año, fechas, modalidad y publicación.
- [ ] Asociar materias y configurar pesos que sumen 100%.
- [ ] Configurar requisitos TIMO, académicos, nota mínima y profesión como datos.
- [ ] Implementar estados de convocatoria y validar transiciones.
- [ ] Proteger edición tras publicación y auditar excepciones.
- [ ] Crear formularios, vistas y navegación para administración.

## Fase 3 — Elegibilidad e inscripción

- [ ] Validar perfil activo y séptimo año.
- [ ] Validar materia de convocatoria abierta y período vigente.
- [ ] Consultar habilitación TIMO mediante el contrato acordado.
- [ ] Validar nota mínima TIMO específica de materia.
- [ ] Validar requisitos académicos adicionales.
- [ ] Rechazar inscripción duplicada en servicio y base de datos.
- [ ] Implementar inscripción propia y asistida con las mismas reglas.
- [ ] Mostrar errores específicos y comprensibles.
- [ ] Implementar estados de inscripción y motivos de cancelación/anulación.
- [ ] Probar elegibilidad, rechazos, duplicatez y persistencia histórica.

## Fase 4 — Gestión de inscritos y evaluación

- [ ] Crear listado de inscritos por convocatoria/materia.
- [ ] Filtrar profesores por materias asignadas en backend.
- [ ] Implementar listados para tribunales/jurados.
- [ ] Implementar presentado/no presentado, cancelación y reasignación autorizadas.
- [ ] Crear formulario de puntajes y observaciones.
- [ ] Validar asignación docente, estado de inscripción y estado de convocatoria.
- [ ] Validar puntajes numéricos entre 0 y 100 y exigir ambos componentes.
- [ ] Implementar servicio central de pesos, cálculo final, redondeo, escala y aprobación.
- [ ] Probar límites de escala, requisitos mínimos y estados `PENDIENTE/APROBADO/REPROBADO/NO_PRESENTADO/ANULADO`.
- [ ] Auditar registro/cambio de evaluación.

## Fase 5 — Revisión, publicación y Ver

- [ ] Implementar el flujo de revisión aprobado por negocio.
- [ ] Implementar publicación solo para Director, Subdirector o superusuario.
- [ ] Impedir publicación incompleta o no revisada.
- [ ] Registrar actor, fecha, estado y evento de publicación.
- [ ] Bloquear cambios normales posteriores a publicar.
- [ ] Mantener inscripción publicada en Inscripciones registradas.
- [ ] Cambiar acción de `Evaluar` a `Ver` únicamente después de publicar.
- [ ] Mostrar puntajes, nota, estado y observaciones en modo solo lectura.
- [ ] Rechazar ediciones publicadas incluso mediante petición directa.
- [ ] Probar permisos y ruta de excepción auditada.

## Fase 6 — Trayectorias e historial

- [ ] Crear administración de profesiones y requisitos.
- [ ] Calcular elegibilidad a partir de resultados publicados.
- [ ] Mostrar requisitos, materias aprobadas/pendientes y estado global.
- [ ] Marcar trayectoria como recomendación cuando requiera revisión externa.
- [ ] Implementar historial ÉXTASIS filtrado por estudiante autenticado.
- [ ] Impedir acceso de estudiantes a resultados ajenos/no publicados como oficiales.
- [ ] Aplicar alcance de Jefe de Casa y profesor en sus vistas.

## Fase 7 — Certificados y reportes

- [ ] Implementar generación de certificado/historial/constancia vinculados a resultado publicado.
- [ ] Registrar actor, fecha y referencia del documento.
- [ ] Definir controles de autenticidad y reemisión.
- [ ] Crear reportes por año, materia, convocatoria y casa según permisos.
- [ ] Incluir inscritos, presentes/ausentes, aprobados/reprobados, distribución, promedios, evolución y elegibilidad.
- [ ] Documentar fórmulas y comprobar que las consultas usen datos persistidos.

## Fase 8 — Seguridad, pruebas y entrega

- [ ] Reutilizar autenticación y RBAC existente.
- [ ] Validar permisos en vistas, servicios y consultas de objetos.
- [ ] Probar profesor limitado a materia asignada.
- [ ] Probar estudiante limitado a sus propios datos.
- [ ] Probar Jefe de Casa limitado a su casa.
- [ ] Probar publicación restringida e inmutabilidad.
- [ ] Probar auditoría con actor, fecha, motivo y valores previos/nuevos.
- [ ] Probar migraciones en base limpia y base con datos existentes.
- [ ] Implementar interfaz responsive, accesible y consistente con el dashboard.
- [ ] Ejecutar suite de pruebas, revisar seguridad y adjuntar evidencia al PR `[exámenes] ...`.

## Definition of Done

- Requisitos Must implementados y probados.
- Dependencias TIMO y Gestión académica conectadas mediante contratos definidos.
- La inscripción valida curso, fechas, duplicidad y prerrequisitos.
- Solo profesores asignados evalúan y solo Dirección/superusuario publica.
- Publicados permanecen visibles mediante `Ver` en solo lectura.
- Privacidad, auditoría y migraciones validadas.
- Certificados y reportes cumplen prioridades acordadas y usan datos persistidos.
