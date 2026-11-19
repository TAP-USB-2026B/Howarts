# Especificaciones funcionales — ÉXTASIS

## 1. Propósito

Especifica el comportamiento esperado del módulo de Exámenes Terribles de Alta Sabiduría e Invocaciones Secretas (ÉXTASIS), con trazabilidad hacia `requerimentsEXT.md` y `epicasHistoriasUsuarioEXT.md`.

El módulo reutiliza autenticación/RBAC, estudiantes, profesores, materias, cursos, historial y resultados TIMO. No crea un sistema de login alternativo.

## 2. Actores y permisos

| Actor | Capacidades funcionales |
|---|---|
| Director/Subdirector | Administrar convocatorias, validar y publicar resultados, consultar reportes globales y ver resultados publicados |
| Administrador académico autorizado | Configurar convocatorias, materias y requisitos; gestionar inscritos según permisos asignados |
| Profesor asignado | Consultar inscritos y evaluar solo materias asignadas; ver resultados publicados en solo lectura; no publicar |
| Jefe de Casa | Consultar rendimiento de estudiantes de su casa |
| Estudiante | Inscribirse si es elegible; consultar únicamente sus inscripciones, resultados, certificados y trayectorias |
| Superusuario | Acceso administrativo y publicación según política Django |
| Otros roles | Sin acceso administrativo salvo permiso explícito |

La autorización debe verificarse en backend, en vistas y servicios. La interfaz no es una frontera de seguridad.

## 3. Especificaciones por funcionalidad

### EXT-F01 — Administrar convocatoria

**Actores:** Director, Subdirector o personal autorizado.  
**Datos:** año académico; fechas de apertura/cierre de inscripción; fecha/modalidad de examen; fecha de publicación; materias y requisitos.

**Flujo:**
1. El actor crea una convocatoria.
2. El sistema verifica el permiso y valida fechas.
3. La convocatoria se guarda en `BORRADOR`.
4. Se configuran materias, pesos, requisitos TIMO, requisitos académicos y fechas.
5. El actor abre la convocatoria cuando esté preparada.
6. El sistema registra estados y auditoría.

**Estados:** `BORRADOR`, `ABIERTA`, `CERRADA`, `EN_EVALUACION`, `PUBLICADA`, `ANULADA`.

**Reglas:** una convocatoria publicada no se modifica silenciosamente; los cambios excepcionales se autorizan y auditan. Solo una convocatoria abierta dentro del período permite inscripción.

### EXT-F02 — Configurar materia y requisitos

**Actores:** administrador académico autorizado.  
**Datos:** materia existente, pesos teórico/práctico, nota mínima de aprobación, requisitos TIMO y académicos y requisitos profesionales aplicables.

**Reglas:**
- Pesos suman 100%.
- Las reglas se persisten como datos, no se escriben en vistas o plantillas.
- La materia debe pertenecer a la convocatoria.
- Los requisitos profesionales son independientes del umbral general de aprobación.

### EXT-F03 — Validar elegibilidad ÉXTASIS

**Actor:** sistema al intentar inscribir.  
**Datos de evaluación:** perfil/estado del estudiante, año académico, materia y convocatoria, período de inscripción, estado de habilitación TIMO y requisitos adicionales.

**Flujo:** validar secuencialmente los criterios; ante el primer fallo, rechazar con mensaje comprensible y regla incumplida; si todos pasan, permitir inscripción.

**Reglas obligatorias:**
- Perfil activo.
- Séptimo año.
- Materia de la convocatoria y convocatoria `ABIERTA`.
- Fecha actual en el período de inscripción.
- Habilitación TIMO publicada necesaria para la materia.
- Requisitos adicionales definidos para materia/carrera.
- No existe inscripción duplicada para estudiante, convocatoria y materia.

**Decisión pendiente:** cada materia ÉXTASIS debe definir qué TIMO previo requiere y cuál es su umbral. No se debe inferir solo por coincidencia del nombre de la materia.

### EXT-F04 — Inscribir estudiante

**Actores:** estudiante elegible o personal autorizado.  
**Flujo:** seleccionar convocatoria/materia, validar elegibilidad, crear inscripción `INSCRITO`, registrar fecha y actor, confirmar.

**Errores:** perfil inválido; año incorrecto; convocatoria cerrada; fuera de fecha; TIMO pendiente/no habilitado; requisito académico faltante; duplicado. El mensaje debe ser específico y no exponer datos de terceros.

**Reglas:** la unicidad se impone en backend/base de datos; una inscripción anulada/cancelada se conserva históricamente.

### EXT-F05 — Gestionar inscritos

**Actores:** profesor de materia asignada y administración autorizada.

**Capacidades:** listar inscritos; preparar listados de tribunal/jurado; marcar presentado/no presentado; cancelar con motivo; reasignar mediante operación autorizada.

**Reglas:** el profesor ve solo sus materias asignadas; cancelación y reasignación registran usuario, fecha y motivo; estados disponibles: `INSCRITO`, `CANCELADO`, `PRESENTADO`, `NO_PRESENTADO`, `ANULADO`.

### EXT-F06 — Registrar evaluación

**Actor:** profesor asignado.  
**Datos:** puntaje teórico, puntaje práctico, observaciones, evaluador, fecha y estado de validación.

**Precondiciones:** inscripción válida; profesor asignado; resultado no publicado; convocatoria habilitada para evaluación.

**Flujo:**
1. Abrir la inscripción mediante `Evaluar`.
2. Validar permisos y estado.
3. Capturar puntajes y observaciones.
4. Validar rango 0–100 y completitud.
5. Calcular puntaje final y calificación.
6. Guardar resultado y auditoría.

**Reglas:** un profesor no evalúa materias no asignadas; resultado publicado no admite edición normal; pesos proceden de configuración de la materia/convocatoria.

### EXT-F07 — Calcular nota y estado

**Cálculo:** puntaje final = teórico × peso teórico + práctico × peso práctico, usando pesos como proporciones que suman 1.

**Escala:**

| Puntaje final | Nota | Aprobatoria general |
|---:|---|---|
| 95–100 | S | Sí |
| 85–<95 | EE | Sí |
| 70–<85 | A | Sí |
| 60–<70 | I | No |
| 40–<60 | D | No |
| 0–<40 | T | No |

**Estados de resultado:** `PENDIENTE`, `APROBADO`, `REPROBADO`, `NO_PRESENTADO`, `ANULADO`.

**Reglas:** se exige puntaje completo y válido; se compara con la nota mínima de la materia; para elegibilidad profesional se compara cada resultado publicado con el requisito propio de la profesión.

**Decisión pendiente:** definir decimales y regla de redondeo antes de producción y probar límites de rango.

### EXT-F08 — Revisar y publicar

**Actores:** Director, Subdirector o superusuario.  
**Precondiciones:** evaluación completa, puntajes válidos, revisión realizada y permiso de publicación.

**Flujo:** revisar datos; confirmar publicación; persistir `is_published`/estado oficial; registrar responsable y fecha; recalcular trayectorias; habilitar consulta y certificados.

**Reglas:** profesor no publica; incompletos no se publican; una publicación es inmutable en el flujo normal.

**Decisión pendiente:** el contexto menciona revisión, pero no especifica revisor separado, firma, publicación individual o por convocatoria. Debe decidirse antes de desarrollar esa parte.

### EXT-F09 — Ver resultado publicado

**Actores:** Dirección, profesor asignado, Jefe de Casa según alcance y estudiante propietario, conforme a permisos.  
**Precondición:** resultado publicado.

**Flujo:** mantener la inscripción visible en **Inscripciones registradas**; reemplazar `Evaluar` por `Ver`; mostrar puntajes, nota, aprobación, observaciones y estado de publicación.

**Reglas:** campos de solo lectura sin posibilidad de escritura por UI o petición directa; estudiante solo consulta sus resultados; Jefe de Casa solo su casa; profesor solo materias asignadas. Resultado no publicado no aparece como resultado oficial.

**Correcciones:** únicamente operación excepcional autorizada, con motivo, actor, fecha y valores anterior/nuevo conservados.

### EXT-F10 — Configurar trayectorias profesionales

**Actor:** personal académico autorizado.  
**Datos:** código/nombre de profesión, descripción, materias requeridas y nota mínima por materia.

**Flujo:** crear o editar trayectoria, validar requisitos, guardar cambios auditados.

**Reglas:** requisitos son datos y no reglas incrustadas en código; la configuración debe permitir distintas exigencias profesionales.

### EXT-F11 — Calcular y consultar elegibilidad profesional

**Actores:** sistema y estudiante propietario.  
**Entrada:** requisitos configurados y resultados ÉXTASIS publicados.

**Salida por trayectoria:** materias necesarias, mínimas, aprobadas y pendientes; estado `elegible`, `pendiente` o `no elegible`.

**Reglas:** solo resultados publicados cuentan; un requisito faltante o no alcanzado impide marcar elegible; la recomendación no garantiza una admisión externa.

### EXT-F12 — Consultar historial

**Actor:** estudiante propietario; roles institucionales según alcance.  
**Contenido:** convocatorias, materias, inscripciones, estados, resultados, certificaciones y trayectorias.

**Reglas:** propiedad de datos validada en backend; resultados no publicados no se presentan como oficiales; los publicados son solo lectura.

### EXT-F13 — Generar certificado/constancia

**Actor:** personal autorizado o estudiante si la política institucional lo permite.  
**Precondición:** resultado publicado.

**Flujo:** seleccionar resultado, verificar propiedad/permisos, generar certificado o constancia, guardar referencia persistente y auditoría de emisión.

**Reglas:** documentos se vinculan al estudiante y resultado; no alteran nota original; registrar actor y fecha. Debe definirse formato, mecanismo de autenticidad y política de reemisión.

### EXT-F14 — Consultar reportes

**Actores:** Director, Subdirector, roles globales y Jefe de Casa limitado a su casa.

**Filtros:** año, convocatoria, materia, casa y estudiante según permiso.

**Métricas:** inscritos; presentes/ausentes; aprobados/reprobados; distribución de notas; promedios por materia/casa; elegibilidad profesional; evolución histórica; estudiantes próximos a graduarse.

**Reglas:** resultados persistidos como fuente; filtros autorizados; definir fórmulas de promedio y criterio de “próximo a graduarse”.

## 4. Auditoría transversal

Registrar actor, fecha/hora, acción, entidad, motivo y valores anterior/nuevo cuando aplique para convocatoria, requisitos, inscripciones, reasignaciones, asistencias, evaluaciones, cambios de estado, publicación, trayectorias y certificados. Los usuarios funcionales no pueden alterar los registros.

## 5. Integraciones y datos

- TIMO expone servicio/contrato de habilitación por estudiante, materia y resultado publicado.
- Gestión académica aporta cursos, materias, año y asignación profesor–materia.
- Estudiantes/Profesores aportan perfil, casa y estado activo.
- Mantener unicidad de inscripción y relaciones persistentes; migraciones reproducibles.

## 6. Requisitos de interfaz

- Sección del dashboard por rol con convocatorias, materias, inscritos, evaluación, publicación, historial, trayectorias y reportes.
- Mensajes de rechazo específicos y estados distinguibles visualmente además del color.
- Pantalla `Ver` de solo lectura para resultados publicados.
- Diseño responsive y accesible, consistente con AdminLTE/Hogwarts.

## 7. Decisiones de negocio pendientes

1. Mapeo exacto de materia ÉXTASIS a TIMO requerido y nota mínima.
2. Regla de redondeo del puntaje final.
3. Flujo/autoridad de revisión y alcance de publicación (resultado o convocatoria).
4. Quién puede cancelar/reasignar y quién puede corregir excepcionalmente una publicación.
5. Formato y autenticidad de certificados y criterio de reemisión.
6. Fórmulas de promedios, ranking y definición de graduación próxima.
