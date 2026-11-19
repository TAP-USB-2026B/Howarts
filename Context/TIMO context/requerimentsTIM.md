# Requerimientos — Módulo de exámenes TIMO

## 1. Propósito y alcance

Este documento transforma el contexto TIMO en requisitos funcionales y no funcionales verificables. El módulo gestiona convocatorias para estudiantes de quinto año, inscripción por materia, evaluación, publicación de resultados y habilitación para asignaturas avanzadas.

El módulo reutiliza autenticación y RBAC existentes. No crea otro login ni altera el flujo de autenticación.

### Prioridades

- **Must:** necesario para el flujo principal y los criterios de cierre.
- **Should:** necesario para completar consultas o trazabilidad, pero puede desplegarse incrementalmente.
- **Could:** opcional para la primera entrega.

## 2. Requisitos funcionales

### Convocatorias

**REQ-TIM-F-001 — Crear convocatoria**  
**Prioridad:** Must  
El sistema debe permitir a Director, Subdirector o administrador académico autorizado crear una convocatoria TIMO asociada a un año académico.

**Criterios de aceptación:**
- La convocatoria registra año académico, fechas de inscripción, fecha de evaluación y fecha de publicación.
- La convocatoria inicia en estado `BORRADOR`.
- Solo roles autorizados pueden crearla.

**REQ-TIM-F-002 — Configurar materias y reglas**  
**Prioridad:** Must  
El sistema debe permitir asociar materias evaluadas a una convocatoria y definir por materia sus pesos teórico/práctico, nota mínima y requisitos previos.

**Criterios de aceptación:**
- La suma de los pesos de evaluación es 100%.
- Los pesos y notas mínimas se almacenan como configuración y no se duplican en vistas o plantillas.
- Los requisitos previos pueden validarse de forma consistente.

**REQ-TIM-F-003 — Gestionar estados de convocatoria**  
**Prioridad:** Must  
El sistema debe gestionar los estados `BORRADOR`, `ABIERTA`, `CERRADA`, `EN_EVALUACION`, `PUBLICADA` y `ANULADA`.

**Criterios de aceptación:**
- Solo usuarios autorizados pueden cambiar el estado.
- Una convocatoria publicada no se modifica silenciosamente.
- Toda corrección posterior queda registrada con responsable y fecha.

### Inscripción

**REQ-TIM-F-004 — Inscribir estudiante elegible**  
**Prioridad:** Must  
El sistema debe permitir que un estudiante o personal autorizado inscriba al estudiante en una materia TIMO disponible.

**Criterios de aceptación:**
- El estudiante tiene perfil activo y cursa quinto año.
- La materia pertenece a una convocatoria abierta y el período está vigente.
- Se validan requisitos previos de la materia.
- La solicitud se rechaza si ya existe inscripción para el mismo estudiante y materia de la convocatoria.
- El error explica qué regla no se cumple.

**REQ-TIM-F-005 — Administrar estado de inscripción**  
**Prioridad:** Must  
El sistema debe admitir los estados `INSCRITO`, `CANCELADO`, `PRESENTADO`, `NO_PRESENTADO` y `ANULADO`.

**Criterios de aceptación:**
- Los cambios de estado requieren autorización.
- Cancelaciones y anulaciones registran motivo cuando corresponda.
- La inscripción histórica no desaparece por una cancelación o publicación.

### Evaluación y calificación

**REQ-TIM-F-006 — Consultar inscritos asignados**  
**Prioridad:** Must  
El profesor debe poder consultar inscripciones únicamente de las materias que tenga asignadas en Gestión académica.

**Criterios de aceptación:**
- La relación profesor–materia se valida en backend.
- Un profesor no puede consultar ni evaluar inscripciones de materias no asignadas.
- El acceso no depende solamente de ocultar enlaces en la interfaz.

**REQ-TIM-F-007 — Registrar evaluación**  
**Prioridad:** Must  
El profesor asignado debe poder registrar puntaje teórico, puntaje práctico, observaciones, identidad del evaluador y fecha de registro mientras el resultado no esté publicado.

**Criterios de aceptación:**
- Ambos puntajes son obligatorios para completar el resultado y están entre 0 y 100.
- Los pesos configurados determinan el puntaje final.
- No se puede editar un resultado publicado mediante la operación normal de evaluación.

**REQ-TIM-F-008 — Calcular nota oficial**  
**Prioridad:** Must  
El sistema debe calcular el puntaje final y convertirlo a la escala oficial en una única regla de dominio o servicio.

| Nota | Rango | Aprobatoria |
|---|---:|---|
| S | 95–100 | Sí |
| EE | 85–94 | Sí |
| A | 70–84 | Sí |
| I | 60–69 | No |
| D | 40–59 | No |
| T | 0–39 | No |

**Criterios de aceptación:**
- Se prueban los límites de cada rango, inclusive ambos extremos.
- Se rechazan puntajes fuera de rango o incompletos.
- Se determina aprobación comparando la nota obtenida con la nota mínima configurada para la materia.

**REQ-TIM-F-009 — Revisar y publicar resultados**  
**Prioridad:** Must  
El sistema debe permitir revisar y publicar resultados completos. Solo Director, Subdirector o superusuario puede realizar la publicación oficial.

**Criterios de aceptación:**
- Un profesor puede evaluar, pero no publicar.
- No se publica un resultado incompleto.
- La publicación registra responsable, fecha y estado.
- La publicación actualiza el estado de la convocatoria y habilita las consultas permitidas.

**REQ-TIM-F-010 — Ver resultado publicado**  
**Prioridad:** Must  
Después de evaluación, revisión y publicación, el sistema debe conservar la inscripción en el listado y reemplazar la acción `Evaluar` por `Ver`.

**Criterios de aceptación:**
- `Ver` solo aparece para resultados publicados.
- Muestra puntajes, puntaje final, nota, estado y observaciones.
- Los campos son de solo lectura y no permiten escritura ni modificación.
- Una eventual corrección excepcional requiere autorización y auditoría.

### Habilitación académica

**REQ-TIM-F-011 — Configurar requisito de asignatura avanzada**  
**Prioridad:** Must  
El sistema debe permitir configurar como dato la nota TIMO mínima para habilitar cada asignatura avanzada.

**REQ-TIM-F-012 — Calcular y exponer habilitación**  
**Prioridad:** Must  
Al publicar el resultado, el sistema debe calcular si el estudiante queda `HABILITADO`, `NO_HABILITADO` o `PENDIENTE` para la asignatura avanzada.

**Criterios de aceptación:**
- La habilitación se deriva de resultados publicados y requisitos configurados.
- ÉXTASIS y Gestión académica consultan la habilitación mediante un servicio o contrato definido.
- La regla no depende de texto libre ni de duplicación en plantillas.

### Consulta, certificados y reportes

**REQ-TIM-F-013 — Consultar historial propio**  
**Prioridad:** Must  
El estudiante debe consultar sus inscripciones e historial, sin acceder a información de otros estudiantes.

**Criterios de aceptación:**
- Los resultados no publicados no se muestran como oficiales.
- El filtrado de propiedad se aplica en backend.
- La vista `Ver` respeta el estado publicado.

**REQ-TIM-F-014 — Consultar reportes académicos**  
**Prioridad:** Should  
Los roles autorizados deben consultar resultados y agregados por estudiante, curso, año, materia y casa.

**Criterios de aceptación:**
- Incluye promedios, distribución de notas, ranking por casa, habilitación y evolución histórica.
- Los reportes usan datos persistidos.
- El alcance de consulta se restringe según rol.

**REQ-TIM-F-015 — Emitir certificado TIMO**  
**Prioridad:** Could  
El sistema puede generar certificados digitales vinculados a un resultado publicado.

**Criterios de aceptación:**
- El documento se basa en el resultado publicado.
- El certificado no permite modificar la nota original.

## 3. Requisitos de seguridad y trazabilidad

**REQ-TIM-S-001 — Reutilizar autenticación existente**  
El módulo debe utilizar el login y logout existentes y no crear credenciales ni sesión alternativas.

**REQ-TIM-S-002 — Aplicar permisos RBAC**  
El backend debe aplicar permisos por rol: Dirección administra y publica; el profesor evalúa solo materias asignadas; Jefe de departamento consulta sus asignaturas; el estudiante consulta solo sus datos.

**REQ-TIM-S-003 — Proteger operaciones**  
Las vistas deben requerir autenticación y los servicios deben volver a validar permisos y propiedad de datos.

**REQ-TIM-S-004 — Auditar operaciones**  
El sistema debe registrar actor, acción, fecha/hora, objeto afectado y detalles de cambios para altas, cambios de estado, evaluación, publicación y correcciones excepcionales. Cuando se modifique información, debe conservar el valor anterior y el nuevo.

**REQ-TIM-S-005 — Proteger resultados publicados**  
El sistema debe impedir cambios normales a resultados publicados y mantenerlos visibles en el historial académico.

## 4. Requisitos de datos e integración

**REQ-TIM-D-001 — Integración académica**  
Las convocatorias, materias, cursos, años, estudiantes y profesores deben relacionarse con las entidades de Gestión académica y Estudiantes/Profesores; no se deben mantener catálogos paralelos contradictorios.

**REQ-TIM-D-002 — Persistencia consistente**  
Las inscripciones deben ser únicas por estudiante, convocatoria y materia. Las consultas frecuentes deben poder filtrarse por año, estudiante, materia y estado.

**REQ-TIM-D-003 — Migraciones**  
Los cambios de esquema deben implementarse en migraciones Django reproducibles y reversibles cuando sea viable, sin pérdida inesperada de datos.

## 5. Requisitos de calidad y pruebas

**REQ-TIM-Q-001 — Pruebas automatizadas**  
Las reglas críticas deben tener pruebas para elegibilidad, duplicados, límites de puntuación, seis rangos de nota, habilitación, permisos, publicación, privacidad, auditoría y reportes.

**REQ-TIM-Q-002 — Arquitectura mantenible**  
La lógica de dominio debe mantenerse fuera de plantillas; modelos, servicios, vistas, formularios, permisos y pruebas deben tener responsabilidades separadas.

**REQ-TIM-Q-003 — Interfaz**  
El módulo debe integrarse al dashboard por rol, ser responsive y accesible, y explicar claramente los rechazos de inscripción.

## 6. Dependencias

- Gestión de estudiantes y profesores: perfiles activos, curso/año, casa y relaciones docentes.
- Gestión académica: materias, cursos, asignaciones de docentes y asignaturas avanzadas.
- ÉXTASIS: consulta de la habilitación TIMO.
- Autenticación/RBAC y dashboard existentes.

## 7. Fuera de alcance de la primera entrega

- Sistema de autenticación nuevo.
- Certificados digitales obligatorios; son opcionales.
- Microservicios o infraestructura distribuida.
- Reglas de habilitación fijadas en código o plantillas en lugar de configuración académica.
