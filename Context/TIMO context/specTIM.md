# Especificaciones funcionales — TIMO

## 1. Propósito

Especifica el comportamiento esperado del módulo de Títulos Indispensables de Magia Ordinaria (TIMO), con trazabilidad hacia `requerimentsTIM.md` y `epicasHistoriasUsuarioTIM.md`.

El módulo opera sobre el login, RBAC, perfiles, materias, cursos y docentes ya existentes. No crea autenticación independiente ni catálogos académicos duplicados.

## 2. Actores y permisos

| Actor | Capacidades funcionales |
|---|---|
| Director/Subdirector | Administrar convocatorias, revisar y publicar resultados, consultar reportes globales y ver resultados publicados |
| Administrador académico autorizado | Crear/configurar convocatorias y gestionar inscripciones según permisos asignados |
| Profesor asignado | Consultar inscritos y evaluar solamente las materias asignadas; ver resultados publicados en solo lectura; no publicar |
| Jefe de departamento | Consultar inscripciones y resultados de las asignaturas bajo su ámbito |
| Estudiante | Inscribirse si cumple requisitos y consultar solamente sus propios datos |
| Superusuario | Acceso administrativo y publicación según política Django |
| Otros roles | Sin acceso salvo permiso explícito |

Toda autorización se valida en backend, tanto en las vistas como en los servicios. Ocultar un botón no concede ni revoca permisos.

## 3. Especificaciones por funcionalidad

### TIM-F01 — Administrar convocatoria

**Actores:** Director, Subdirector o administrador académico autorizado.  
**Propósito:** configurar una convocatoria anual TIMO.

**Datos de entrada:** año académico; fechas de apertura/cierre de inscripción, evaluación y publicación; materias; reglas por materia.

**Flujo principal:**
1. El actor inicia la creación de una convocatoria.
2. El sistema valida autorización y coherencia de fechas.
3. Se registra la convocatoria en estado `BORRADOR`.
4. El actor agrega las materias y sus reglas.
5. El actor cambia el estado para abrir la inscripción cuando esté lista.
6. El sistema registra el actor, fecha y cambios de estado.

**Reglas:**
- Estados admitidos: `BORRADOR`, `ABIERTA`, `CERRADA`, `EN_EVALUACION`, `PUBLICADA`, `ANULADA`.
- Solo una convocatoria `ABIERTA` acepta inscripciones.
- Una convocatoria publicada no se modifica silenciosamente; una corrección autorizada deja auditoría y conserva el historial.
- La convocatoria está asociada a un año académico y a materias existentes en Gestión académica.

**Errores:** usuario sin permiso; fechas incoherentes; materia no disponible; transición de estado no permitida.

**Resultado:** convocatoria persistida y visible solo para roles con acceso.

### TIM-F02 — Configurar materia de convocatoria

**Actores:** Director, Subdirector o administrador académico autorizado.  
**Datos:** materia académica, peso teórico, peso práctico, nota mínima TIMO y prerrequisitos aplicables.

**Flujo:** seleccionar materia existente, definir reglas, validar y guardar.

**Reglas:**
- Los pesos teórico y práctico suman 100%.
- La nota mínima se configura por materia y no se codifica en plantillas.
- Las reglas y prerrequisitos se almacenan y consultan desde servicios.
- La materia debe pertenecer a la convocatoria.

**Resultado:** materia evaluable configurada para esa convocatoria.

### TIM-F03 — Inscribir a un estudiante

**Actores:** estudiante o personal autorizado.  
**Datos:** convocatoria y materia seleccionada; estudiante autenticado o estudiante elegido por el operador autorizado.

**Precondiciones:** perfil activo; curso/año académico igual a quinto; convocatoria `ABIERTA`; fecha actual dentro del período; materia asociada; prerrequisitos satisfechos.

**Flujo principal:**
1. El actor selecciona una materia disponible.
2. El sistema valida perfil, año, estado y fechas de convocatoria.
3. El sistema valida prerrequisitos.
4. El sistema verifica que no exista inscripción duplicada para estudiante, convocatoria y materia.
5. El sistema crea la inscripción en estado `INSCRITO` y registra auditoría.
6. El sistema confirma la inscripción.

**Rechazos y mensajes:**
- perfil de estudiante inexistente o inactivo;
- no cursa quinto año;
- convocatoria cerrada/no abierta o período vencido;
- materia fuera de la convocatoria;
- prerrequisito académico no satisfecho;
- inscripción duplicada.

El mensaje identifica la regla concreta que falló y no revela datos de otros estudiantes.

### TIM-F04 — Administrar estado de inscripción

**Actores:** personal autorizado y roles operativos permitidos.  
**Estados:** `INSCRITO`, `CANCELADO`, `PRESENTADO`, `NO_PRESENTADO`, `ANULADO`.

**Flujo:** el actor selecciona la inscripción, solicita un cambio, aporta motivo cuando sea cancelación/anulación, el sistema autoriza, persiste el cambio y registra auditoría.

**Reglas:** la inscripción se conserva en el historial; cambios no autorizados se rechazan; el motivo y responsable son consultables por roles autorizados.

### TIM-F05 — Consultar inscritos por materia asignada

**Actor:** profesor.  
**Entrada:** materia/convocatoria asignada.

**Flujo:** el sistema verifica relación activa profesor–materia en Gestión académica; lista las inscripciones de esa materia con estudiante, casa, estado y datos necesarios para organizar la evaluación.

**Reglas:**
- No se permite enumerar ni consultar estudiantes de materias no asignadas.
- El filtro se aplica en backend.
- Los datos mostrados se limitan a los necesarios para la función docente.

**Error:** materia no asignada o usuario sin rol docente; acceso denegado.

### TIM-F06 — Registrar evaluación

**Actor:** profesor asignado.  
**Datos:** puntaje teórico, puntaje práctico, observaciones y evaluador autenticado; la fecha se registra automáticamente.

**Precondiciones:** inscripción válida; materia asignada al profesor; resultado no publicado; convocatoria en estado que permita evaluación.

**Flujo:**
1. El profesor abre la inscripción y selecciona `Evaluar`.
2. El sistema valida asignación y estado.
3. El profesor introduce los dos puntajes y observaciones.
4. El sistema valida que cada puntaje sea numérico y esté entre 0 y 100.
5. El sistema calcula el puntaje final y la calificación.
6. El sistema guarda evaluador, fecha, observaciones, puntajes y estado de resultado.
7. La acción queda auditada.

**Reglas:** puntajes incompletos no completan resultado; si ya está publicado, se rechaza la edición normal.

### TIM-F07 — Calcular puntaje, nota y aprobación

**Entrada:** puntajes teórico/práctico y pesos configurados en la materia.

**Cálculo:** puntaje final = puntaje teórico × peso teórico + puntaje práctico × peso práctico, con los pesos expresados como proporciones que suman 1 (o porcentajes divididos por 100).

**Conversión oficial:**

| Puntaje final | Nota | Aprobación general |
|---:|---|---|
| 95–100 | S | Sí |
| 85–<95 | EE | Sí |
| 70–<85 | A | Sí |
| 60–<70 | I | No |
| 40–<60 | D | No |
| 0–<40 | T | No |

La aprobación TIMO de una materia se compara además con la nota mínima configurada para habilitación avanzada. La conversión y comparación residen en una regla central, no en la plantilla.

**Decisión pendiente:** los contextos no fijan cuántos decimales conservar ni la regla de redondeo del puntaje ponderado. Debe definirse antes de producción y probarse en los límites.

### TIM-F08 — Revisar y publicar resultado

**Actores:** Director, Subdirector o superusuario.  
**Precondiciones:** resultado completo; puntajes válidos; evaluación revisada; permiso de publicación.

**Flujo:**
1. El responsable abre la lista de resultados pendientes.
2. Revisa puntajes, cálculo y observaciones.
3. Confirma la publicación.
4. El sistema marca el resultado publicado, registra responsable/fecha y audita la acción.
5. Se actualiza la elegibilidad avanzada del estudiante.

**Reglas:** profesores no publican; resultados incompletos no se publican; resultados ya publicados no se vuelven a publicar ni editar por el flujo normal.

**Decisión pendiente:** se define revisión previa, pero no se fija si es una aprobación separada, quién la registra ni si se publica por resultado o en lote. La primera implementación debe escoger explícitamente una política y documentarla.

### TIM-F09 — Ver resultado publicado

**Actores:** Dirección, profesor asignado y estudiante propietario, dentro de sus permisos.  
**Precondición:** resultado publicado.

**Flujo:** la inscripción permanece en el listado; la acción cambia de `Evaluar` a `Ver`; el sistema presenta puntajes, final, nota, aprobación, observaciones y estado de publicación.

**Reglas:**
- Todos los campos son de solo lectura y no aceptan cambios por teclado, formulario ni petición directa.
- Para estudiantes, la consulta se restringe a sus propios resultados.
- Un resultado pendiente no se presenta como oficial.
- Una corrección excepcional requiere autorización, motivo, registro de valores anterior/nuevo y conservación del historial.

### TIM-F10 — Calcular habilitación avanzada

**Actores:** sistema; consulta de Gestión académica y ÉXTASIS.  
**Entrada:** resultado TIMO publicado y nota mínima configurable por asignatura avanzada.

**Flujo:** al publicar, el sistema compara el resultado con el requisito y guarda `HABILITADO`, `NO_HABILITADO` o `PENDIENTE`.

**Reglas:** solo resultados publicados determinan habilitación; la regla es por materia; los consumidores consultan mediante contrato/servicio y no copian la regla.

### TIM-F11 — Consultar historial del estudiante

**Actor:** estudiante propietario.  
**Salida:** convocatorias, materias inscritas, estados y resultados según publicación.

**Reglas:** filtrar por identidad autenticada en backend; no mostrar resultados ajenos; distinguir resultado pendiente de oficial; la acción `Ver` es de solo lectura.

### TIM-F12 — Consultar reportes académicos

**Actores:** Director, Subdirector y roles académicos autorizados; Jefe de departamento dentro de sus asignaturas.

**Filtros:** estudiante, curso, año, materia y casa.

**Datos:** promedios, distribución `S/EE/A/I/D/T`, ranking por casa, habilitación avanzada y evolución histórica.

**Reglas:** usar datos persistidos; aplicar filtros de permisos; definir denominadores para promedios y reglas de ranking antes de implementar cada informe.

### TIM-F13 — Emitir certificado (opcional)

**Actor:** rol autorizado según política institucional.  
**Precondición:** resultado publicado.

**Flujo:** solicitar certificado, validar resultado y estudiante, generar documento ligado al resultado y registrar emisión.

**Reglas:** el certificado no edita la nota; una nueva emisión debe conservar fecha/actor. La funcionalidad es opcional en la primera entrega.

## 4. Auditoría transversal

Registrar actor, acción, fecha/hora, objeto afectado, motivo y valores anterior/nuevo para creación/cambio de convocatoria, inscripción, evaluación, cambio de estado, publicación y corrección excepcional. Los registros no deben ser modificables por usuarios funcionales.

## 5. Integraciones y datos

- Reutilizar perfiles, año académico, casa, materias, cursos y asignaciones docentes.
- Compartir escala de nota y conceptos comunes con ÉXTASIS.
- Mantener unicidad de inscripción por estudiante, convocatoria y materia.
- Crear migraciones reproducibles y preservar información histórica.

## 6. Requisitos de interfaz

- Entrada desde el dashboard según rol.
- Secciones diferenciadas para convocatorias, materias, inscritos, evaluación, publicación, resultados e informes.
- Mensajes de elegibilidad concretos, estados visibles y fechas en formato localizable.
- Diseño responsive y accesible.

## 7. Decisiones de negocio pendientes

1. Política de redondeo del puntaje final.
2. Flujo formal de revisión y publicación (por resultado o por lote).
3. Quién puede inscribir administrativamente y quién puede corregir resultados publicados.
4. Fórmulas exactas de promedio y ranking por casa.
5. Política de generación, formato y validación de certificados.
