# Contexto del módulo: Exámenes TIMO

## 1. Propósito

El módulo TIMO administra las pruebas oficiales de **Títulos Indispensables de Magia Ordinaria**, equivalentes a los O.W.L. del sistema mágico británico.

Los TIMO se presentan al finalizar el **quinto año** y sirven para determinar si un estudiante posee los conocimientos mínimos necesarios para continuar una asignatura en nivel avanzado en sexto o séptimo año.

Este módulo debe integrarse con:

- autenticación y RBAC existentes;
- perfiles de estudiantes y sus casas;
- gestión académica de materias, cursos y profesores;
- el módulo ÉXTASIS;
- el dashboard y los reportes académicos.

No debe crear otro sistema de autenticación ni modificar el flujo de login.

## 2. Objetivos

- Administrar convocatorias TIMO por año académico y asignatura.
- Inscribir únicamente a estudiantes elegibles de quinto año.
- Registrar tribunales o profesores evaluadores.
- Registrar resultados teóricos y prácticos.
- Calcular automáticamente la calificación oficial.
- Determinar qué materias pueden cursarse en nivel avanzado.
- Consultar resultados e historial académico.
- Generar reportes por materia, estudiante, casa y año.
- Mantener trazabilidad de altas, modificaciones y publicación de resultados.

## 3. Alcance funcional

### 3.1 Convocatorias

El Director, Subdirector o administrador académico puede:

- crear una convocatoria TIMO;
- definir el año académico;
- definir fecha de inscripción, fecha de evaluación y fecha de publicación;
- activar o cerrar la convocatoria;
- agregar las materias evaluadas;
- definir fechas y notas mínimas para cada materia.

Estados sugeridos:

- `BORRADOR`;
- `ABIERTA`;
- `CERRADA`;
- `EN_EVALUACION`;
- `PUBLICADA`;
- `ANULADA`.

Una convocatoria publicada no debe ser modificada silenciosamente. Los cambios posteriores deben quedar registrados en la auditoría.

### 3.2 Inscripción

El sistema puede permitir la inscripción por parte del estudiante o de personal autorizado.

Antes de inscribir, se debe validar:

- que el usuario tenga perfil de estudiante;
- que el estudiante curse quinto año;
- que la materia pertenezca a la convocatoria;
- que exista una convocatoria activa;
- que el período de inscripción siga vigente;
- que no exista una inscripción repetida;
- que se cumplan los requisitos académicos previos definidos para la materia.

Los requisitos rechazados deben mostrar un mensaje comprensible, por ejemplo:

> No cumple el rendimiento previo necesario para inscribirse en Transformaciones avanzadas.

Estados sugeridos de inscripción:

- `INSCRITO`;
- `CANCELADO`;
- `PRESENTADO`;
- `NO_PRESENTADO`;
- `ANULADO`.

### 3.3 Evaluación

La gestión de inscritos debe ofrecer tres operaciones relacionadas con el estado del resultado:

- **Evaluar:** permite al profesor autorizado registrar o actualizar los puntajes teórico y práctico y las observaciones mientras el resultado no haya sido publicado.
- **Publicar:** permite únicamente al Director, Subdirector o superusuario hacer oficial el resultado completo. Un profesor puede evaluar, pero no publicar.
- **Ver:** aparece una vez publicado y muestra los puntajes, la calificación, el estado y las observaciones en modo solo lectura. Los campos no deben permitir escritura ni modificación.

El profesor responsable puede consultar las inscripciones de las materias que evalúa.

Cada examen puede tener:

- prueba teórica;
- prueba práctica;
- puntaje teórico;
- puntaje práctico;
- puntaje final;
- observaciones;
- profesor evaluador;
- fecha de registro.

Los pesos teórico/práctico pueden variar por materia y deben configurarse en la convocatoria o materia, no codificarse por separado en cada vista.

### 3.3.1 Resultado publicado

Una vez finalizadas la evaluación y la revisión, y publicado oficialmente el resultado, la inscripción permanece en el listado de **Inscripciones registradas**. En esa fila, la acción cambia de `Evaluar` a `Ver`; esta opción solo está disponible para resultados publicados.

Al seleccionar `Ver`, el Director, Subdirector, profesor autorizado y estudiante pueden consultar únicamente según su rol:

- puntaje teórico;
- puntaje práctico;
- puntaje final;
- nota `S, EE, A, I, D o T`;
- observaciones;
- estado de publicación;

Los campos se muestran deshabilitados. No deben permitir escribir ni modificar notas u observaciones una vez publicado. La modificación posterior debe estar prohibida o requerir una operación excepcional totalmente autorizada y auditada.

Toda modificación, publicación o cambio de estado debe registrar responsable, fecha, acción y valor anterior cuando corresponda. La inscripción publicada no puede eliminarse como parte de una corrección normal ni debe desaparecer del historial académico.

El estudiante solo puede consultar sus propias inscripciones y resultados publicados o pendientes según su período académico. No puede consultar resultados de otros estudiantes.

### 3.4 Calificación

La escala oficial debe ser única para todo el sistema:

| Nota | Rango | Significado | ¿Aprueba? |
|---|---:|---|---|
| S | 95–100 | Sobresaliente | Sí |
| EE | 85–94 | Excede Expectativas | Sí |
| A | 70–84 | Aceptable | Sí |
| I | 60–69 | Insatisfactorio | No |
| D | 40–59 | Desagradable | No |
| T | 0–39 | Troll | No |

La calificación final debe calcularse en una capa de dominio o servicio, no dentro de la plantilla.

Los puntajes fuera de `0–100`, calificaciones incompletas y modificaciones después de publicar deben ser validadas y rechazadas o autorizadas según el estado.

### 3.5 Habilitación para asignaturas avanzadas

Cada materia puede exigir una nota mínima TIMO para habilitar su nivel avanzado.

Ejemplo:

- Transformaciones Avanzadas requiere `EE` o superior.
- Otra materia puede aceptar `A` o superior.

El sistema debe calcular automáticamente si existe habilitación después de publicar el resultado. La habilitación no debe depender de texto libre ni de duplicar reglas en diferentes vistas.

Estados sugeridos:

- `HABILITADO`;
- `NO_HABILITADO`;
- `PENDIENTE`.

Esta habilitación podrá ser consultada por el módulo ÉXTASIS y por el módulo académico.

### 3.6 Consulta y certificados

El estudiante debe consultar únicamente sus inscripciones y resultados.

El Director, Subdirector y roles autorizados pueden consultar:

- resultados por estudiante;
- resultados por curso y año;
- promedios por materia;
- distribución de calificaciones;
- ranking por casa;
- estudiantes habilitados para materias avanzadas;
- evolución histórica.

Los certificados TIMO son opcionales para la primera entrega. Deben generarse como documentos digitales vinculados al resultado publicado y no pueden cambiarse manualmente.

## 4. Permisos y roles

| Rol | Permisos |
|---|---|
| Director/Subdirector | Administrar convocatorias, evaluar si corresponde, publicar resultados, consultar reportes globales y ver resultados publicados en modo solo lectura |
| Profesor | Evaluar únicamente sus materias asignadas; ver resultados publicados en modo solo lectura; no publicar resultados |
| Jefe de departamento | Consultar inscripciones y resultados de sus asignaturas |
| Estudiante | Consultar únicamente sus propios resultados e inscripciones |
| Otros roles | Sin acceso administrativo salvo permisos explícitamente otorgados |

Las vistas privadas deben protegerse con `login_required` y permisos específicos. Las reglas deben verificarse también en servicios y no confiar exclusivamente en ocultar botones en las plantillas.

## 5. Entidades sugeridas

Los nombres finales pueden ajustarse a las convenciones del proyecto, pero la separación funcional debería ser:

- `ExamType` o configuración equivalente para TIMO;
- `ExamSession` para convocatoria anual;
- `ExamSubject` para una materia dentro de una convocatoria;
- `ExamRequirement` para prerrequisitos y nota mínima;
- `ExamRegistration` para la inscripción del estudiante;
- `ExamResult` para puntajes y calificación final;
- `ExamStatusHistory` o `ExamAuditLog` para trazabilidad;
- `SubjectEligibility` para habilitación futura.

Estas entidades deben relacionarse por identificadores Django, mantener índices en consultas frecuentes y registrar migraciones reproducibles.

## 6. Flujo principal

```text
Crear convocatoria
        ↓
Agregar materias y requisitos
        ↓
Abrir período de inscripción
        ↓
Validar elegibilidad
        ↓
Confirmar inscripción
        ↓
Realizar prueba teórica y práctica
        ↓
Profesor registra puntajes
        ↓
Sistema calcula la nota S/EE/A/I/D/T
        ↓
Resultado pasa a revisión
        ↓
Director o Subdirector publica el resultado
        ↓
Resultado publicado queda disponible como consulta en modo Ver
        ↓
Se calcula la habilitación para materias avanzadas
        ↓
Estudiante consulta el historial y reportes
```

## 7. Diseño y arquitectura

El desarrollo seguirá:

- **DDD:** separar reglas de dominio, como elegibilidad, conversión de puntajes y habilitación, de Django, plantillas y HTTP.
- **Clean Architecture:** organizar casos de uso y dependencias desde las reglas internas hacia infraestructura; Django y la base de datos no deben dominar todo el módulo.
- **Clean Code:** nombres claros, funciones pequeñas, una responsabilidad por función y ausencia de lógica duplicada.
- **SOLID:** especialmente responsabilidad única, sustitución de implementaciones y inversión de dependencias.
- **Arquitectura modular:** el módulo TIMO debe mantener separados modelos, servicios, controladores/vistas, URLs, formularios, plantillas, permisos y pruebas.
- **RBAC:** autorización basada en roles y permisos de Django.
- **TDD:** escribir primero pruebas para reglas críticas, permisos y estados.
- **DRY:** centralizar escala de calificaciones, requisitos y conversión de puntajes.
- **KISS:** evitar microservicios o abstracciones innecesarias; el proyecto es un monolito modular Django.

## 8. Estructura recomendada

```text
Howarts_app/Howarts_app/
├── models/
│   └── exams.py
├── services/
│   └── timoservice.py
├── controllers/
│   └── timo_controller.py
├── templates/ o módulo de plantillas
├── migrations/
└── tests/
    └── test_timo.py
```

Si el crecimiento lo requiere, el módulo podrá extraerse a una aplicación Django independiente dentro del monolito. No se recomienda mezclar toda la lógica en `views.py`.

## 9. Pruebas mínimas

- inscripción de estudiante de quinto año;
- rechazo de inscripción fuera de quinto año;
- rechazo por materia no disponible;
- rechazo por inscripción duplicada;
- cálculo correcto de todas las notas `S, EE, A, I, D, T`;
- rechazo de puntaje fuera de rango;
- habilitación por nota mínima;
- no habilitación por nota inferior;
- profesor autorizado registrando resultados;
- profesor no autorizado rechazado;
- estudiante solo consulta sus resultados;
- resultado publicado con auditoría;
- prevención de modificación sin autorización;
- reportes por año, materia y casa.

Usar `django.test.TestCase`, `SimpleTestCase` para lógica pura y `pytest-django` solo si el equipo decide incorporarlo formalmente.

## 10. Criterios de cierre

- toda regla crítica tiene pruebas automatizadas;
- las migraciones pueden aplicarse y revertirse sin pérdida inesperada;
- las inscripciones validan año y requisitos;
- los profesores solo modifican materias asignadas;
- los resultados requieren revisión y publicación controlada;
- toda modificación queda registrada;
- los estudiantes no pueden ver resultados ajenos;
- los reportes usan datos persistidos;
- no existen datos ficticios en producción;
- el módulo queda documentado y integrado al dashboard según los permisos.

## 11. Convención Git

La rama será `feature/examenes-timo-extasis` y debe desarrollarse desde `devops`.

El Pull Request debe:

- tener título `[exámenes] descripción breve`;
- indicar cambios del módulo TIMO;
- mencionar dependencias académicas;
- incluir migraciones y pruebas;
- describir permisos modificados;
- adjuntar evidencia de ejecución local;
- actualizar el documento si cambia una regla de negocio.