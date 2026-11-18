# Tasks técnicas — Exámenes TIMO

## TS-TIMO-01 — Fundamentos y modelo de datos

- [ ] Definir entidad común de tipo de examen y tipo TIMO.
- [ ] Crear modelo `ExamSession` para convocatorias.
- [ ] Crear modelo `ExamSubject` con materias y pesos.
- [ ] Crear modelo `ExamRequirement` para prerrequisitos y notas mínimas.
- [ ] Crear modelo `ExamRegistration`.
- [ ] Crear modelo `ExamResult`.
- [ ] Crear modelo `SubjectEligibility`.
- [ ] Crear modelos `ExamStatusHistory` y `ExamAuditLog`.
- [ ] Añadir restricciones de unicidad e índices.
- [ ] Crear migraciones iniciales y probar aplicación/reversión.

## TS-TIMO-02 — Convocatorias

- [ ] Implementar caso de uso de creación en estado `BORRADOR`.
- [ ] Implementar edición antes de publicación.
- [ ] Implementar configuración de materias y requisitos.
- [ ] Implementar transición de estados.
- [ ] Bloquear modificaciones silenciosas después de publicación.
- [ ] Registrar cambios en auditoría.
- [ ] Crear vistas y formularios de administración.
- [ ] Crear URLs protegidas por permisos.

## TS-TIMO-03 — Inscripción elegible

- [ ] Validar perfil activo de estudiante.
- [ ] Validar quinto año.
- [ ] Validar materia y convocatoria activa.
- [ ] Validar período de inscripción.
- [ ] Validar prerrequisitos académicos.
- [ ] Validar inscripción duplicada.
- [ ] Implementar códigos de rechazo comprensibles.
- [ ] Implementar inscripción estudiantil y administrativa.
- [ ] Implementar estados de inscripción.

## TS-TIMO-04 — Evaluación y calificación

- [ ] Crear consulta de inscritos para profesor asignado.
- [ ] Validar asignación de materia.
- [ ] Crear formulario de puntajes teórico/práctico.
- [ ] Implementar servicio central de pesos y puntaje final.
- [ ] Implementar conversión única a `S/EE/A/I/D/T`.
- [ ] Rechazar puntajes fuera de `0–100`.
- [ ] Rechazar resultados incompletos.
- [ ] Registrar profesor evaluador, observaciones y fecha.

## TS-TIMO-05 — Habilitación avanzada

- [ ] Configurar nota mínima por materia avanzada.
- [ ] Crear servicio de cálculo de habilitación.
- [ ] Persistir estados `HABILITADO`, `NO_HABILITADO` y `PENDIENTE`.
- [ ] Exponer contrato de consulta para ÉXTASIS.
- [ ] Exponer consulta al módulo académico.
- [ ] Calcular habilitación después de publicación.

## TS-TIMO-06 — Publicación y consulta

- [ ] Implementar revisión previa.
- [ ] Implementar publicación autorizada.
- [ ] Impedir publicación incompleta.
- [ ] Registrar responsable, fecha y estado.
- [ ] Crear consulta de resultados propios del estudiante.
- [ ] Implementar protección en servicios y vistas.
- [ ] Crear certificados opcionales vinculados a resultados publicados.
- [ ] Integrar sección TIMO en el dashboard por rol.

## TS-TIMO-07 — Reportes

- [ ] Crear reportes por estudiante y curso.
- [ ] Crear reportes por año y materia.
- [ ] Crear promedios por materia.
- [ ] Crear distribución de calificaciones.
- [ ] Crear ranking por casa.
- [ ] Crear listado de estudiantes habilitados.
- [ ] Crear consulta histórica.
- [ ] Verificar uso exclusivo de datos persistidos.

## TS-TIMO-08 — Seguridad y pruebas

- [ ] Configurar permisos Django por rol.
- [ ] Añadir validaciones de autorización en servicios.
- [ ] Proteger vistas mediante `login_required`.
- [ ] Escribir pruebas `SimpleTestCase` para calificación y habilitación.
- [ ] Escribir pruebas `TestCase` para inscripción y publicación.
- [ ] Probar permisos de profesor y estudiante.
- [ ] Probar modificaciones posteriores a publicación.
- [ ] Ejecutar pruebas completas y corregir fallos.
- [ ] Validar migraciones y evidencia de ejecución local.

## Definición de terminado

- criterios de todas las historias relacionados implementados;
- pruebas críticas aprobadas;
- permisos validados en backend;
- auditoría presente;
- migraciones reproducibles;
- documentación actualizada;
- Pull Request aprobado según convención `[exámenes] descripción breve`.
