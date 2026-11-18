# Tasks técnicas — Exámenes ÉXTASIS

## TS-EXT-01 — Fundamentos y modelo de datos

- [ ] Reutilizar o integrar entidades comunes de TIMO.
- [ ] Crear configuración de tipo ÉXTASIS.
- [ ] Crear modelo `ExamSession` para convocatorias ÉXTASIS.
- [ ] Crear modelo `ExamSubject` para materias avanzadas.
- [ ] Crear modelo `ExamRequirement` para requisitos TIMO y académicos.
- [ ] Crear modelo `ExamRegistration`.
- [ ] Crear modelo `ExamResult`.
- [ ] Crear `ProfessionalPath` y `ProfessionalRequirement`.
- [ ] Crear modelo `StudentCertification`.
- [ ] Crear `ExamAuditLog` y `ExamStatusHistory`.
- [ ] Añadir índices y restricciones de unicidad.
- [ ] Crear migraciones iniciales.

## TS-EXT-02 — Convocatorias

- [ ] Crear convocatoria en estado `BORRADOR`.
- [ ] Registrar año académico y modalidad.
- [ ] Configurar apertura y cierre de inscripción.
- [ ] Configurar fecha y publicación.
- [ ] Agregar materias y requisitos.
- [ ] Implementar estados sugeridos.
- [ ] Bloquear modificaciones silenciosas después de publicación.
- [ ] Crear vistas y formularios protegidos.

## TS-EXT-03 — Elegibilidad e inscripción

- [ ] Implementar validación de perfil activo.
- [ ] Implementar validación de séptimo año.
- [ ] Validar materia disponible.
- [ ] Validar período de inscripción.
- [ ] Integrar habilitación TIMO mediante servicio.
- [ ] Validar nota mínima TIMO requerida.
- [ ] Validar inscripción duplicada.
- [ ] Validar requisitos adicionales por materia o carrera.
- [ ] Implementar errores específicos por regla incumplida.
- [ ] Implementar estados de inscripción.

## TS-EXT-04 — Gestión de inscritos

- [ ] Crear consulta de inscritos por profesor asignado.
- [ ] Impedir consulta de materias no asignadas.
- [ ] Permitir generación de listados para tribunales.
- [ ] Implementar marcar presentado/no presentado.
- [ ] Implementar cancelación administrativa con motivo.
- [ ] Implementar reasignación autorizada.
- [ ] Registrar cambios en auditoría.

## TS-EXT-05 — Evaluación y calificación

- [ ] Crear formulario de puntajes teórico/práctico.
- [ ] Obtener pesos desde materia o convocatoria.
- [ ] Registrar observaciones, evaluador y fecha.
- [ ] Implementar conversión centralizada a `S/EE/A/I/D/T`.
- [ ] Validar puntajes en `0–100`.
- [ ] Determinar `PENDIENTE`, `APROBADO`, `REPROBADO`, `NO_PRESENTADO` o `ANULADO`.
- [ ] Impedir publicación de resultados incompletos.
- [ ] Registrar revisión previa y estado de validación.

## TS-EXT-06 — Trayectorias profesionales

- [ ] Crear entidades persistidas de profesiones y requisitos.
- [ ] Configurar materias necesarias por profesión.
- [ ] Configurar nota mínima por materia.
- [ ] Implementar cálculo de elegibilidad global.
- [ ] Mostrar materias aprobadas y pendientes.
- [ ] Mostrar estado elegible, pendiente o no elegible.
- [ ] Recalcular solo después de resultados publicados.
- [ ] Añadir aviso de revisión externa cuando corresponda.

## TS-EXT-07 — Publicación, certificados e historial

- [ ] Implementar revisión y publicación autorizada.
- [ ] Impedir publicación incompleta.
- [ ] Registrar responsable, acción y fecha.
- [ ] Crear consulta privada del historial del estudiante.
- [ ] Crear certificado digital vinculado al resultado publicado.
- [ ] Crear constancia por materia.
- [ ] Impedir modificación posterior al resultado original.
- [ ] Integrar ÉXTASIS en el dashboard por rol.

## TS-EXT-08 — Reportes

- [ ] Crear reporte por convocatoria y año.
- [ ] Crear métricas de inscritos y presentes/ausentes.
- [ ] Crear aprobados y reprobados.
- [ ] Crear distribución `S/EE/A/I/D/T`.
- [ ] Crear promedios por materia y casa.
- [ ] Crear elegibilidad profesional.
- [ ] Crear evolución histórica.
- [ ] Crear listado de estudiantes próximos a graduarse.

## TS-EXT-09 — Seguridad y pruebas

- [ ] Configurar permisos Django para cada rol.
- [ ] Validar permisos también en servicios.
- [ ] Proteger vistas con `login_required`.
- [ ] Probar acceso privado del estudiante.
- [ ] Probar permisos de profesor y Jefe de Casa.
- [ ] Escribir pruebas `SimpleTestCase` para calificación y elegibilidad.
- [ ] Escribir pruebas `TestCase` para inscripción y publicación.
- [ ] Probar modificación posterior a publicación.
- [ ] Probar certificados con resultados publicados.
- [ ] Ejecutar migraciones y pruebas completas.

## Definición de terminado

- criterios de todas las historias relacionados implementados;
- integración con TIMO validada mediante contrato;
- pruebas críticas aprobadas;
- certificados inmutables;
- auditoría completa;
- permisos validados en backend;
- migraciones reproducibles;
- documentación actualizada;
- Pull Request aprobado según convención `[exámenes] descripción breve`.
