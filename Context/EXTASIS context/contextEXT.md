# Contexto del módulo: Exámenes ÉXTASIS

## 1. Propósito

El módulo ÉXTASIS administra las evaluaciones avanzadas de **Exámenes Terribles de Alta Sabiduría e Invocaciones Secretas**, equivalentes a los N.E.W.T. del sistema mágico británico.

Los ÉXTASIS se presentan al finalizar el **séptimo año** y certifican que el estudiante completó satisfactoriamente una formación avanzada. Sus resultados sirven para habilitar profesiones como Auror, Sanador, Profesor, Investigador o funcionario del Ministerio.

El módulo debe integrarse con:

- autenticación y RBAC existentes;
- perfiles de estudiantes y sus casas;
- gestión académica de materias y profesores;
- habilitación obtenida mediante los resultados TIMO;
- el historial académico;
- el dashboard y los reportes;
- una futura generación de certificados digitales.

No debe crear otro sistema de autenticación ni modificar el flujo de login.

## 2. Objetivos

- Administrar convocatorias ÉXTASIS por año académico y asignatura.
- Validar el derecho del estudiante a inscribirse.
- Registrar inscripciones y materias evaluadas.
- Permitir que profesores asignados registren resultados teóricos y prácticos.
- Determinar aprobación con la escala oficial de Hogwarts.
- Evaluar requisitos profesionales según las notas obtenidas.
- Permitir consultas por estudiante, materia, curso y año.
- Emitir certificados digitales después de la publicación.
- Mantener auditoría completa de cambios y resultados.

## 3. Alcance funcional

### 3.1 Convocatorias

El Director, Subdirector o personal autorizado puede:

- crear una convocatoria ÉXTASIS;
- elegir el año académico;
- establecer apertura y cierre de inscripción;
- establecer fecha y modalidad del examen;
- agregar materias;
- establecer requisitos de elegibilidad;
- activar, cerrar o cancelar la convocatoria;
- definir la fecha de publicación.

Estados sugeridos:

- `BORRADOR`;
- `ABIERTA`;
- `CERRADA`;
- `EN_EVALUACION`;
- `PUBLICADA`;
- `ANULADA`.

Una convocatoria publicada no debe modificarse silenciosamente.

### 3.2 Inscripción

El estudiante puede inscribirse solo si cumple todas las reglas aplicables:

- perfil activo de estudiante;
- curso séptimo año;
- materia disponible en la convocatoria;
- período de inscripción vigente;
- aprobación o habilitación TIMO previa necesaria;
- no existir inscripción duplicada;
- requisitos adicionales definidos por materia o carrera.

Estados sugeridos:

- `INSCRITO`;
- `CANCELADO`;
- `PRESENTADO`;
- `NO_PRESENTADO`;
- `ANULADO`.

Los errores deben explicitar la regla incumplida, por ejemplo:

- no estar inscrito en séptimo año;
- no haber aprobado el TIMO requerido;
- no cumplir la nota mínima de la materia;
- haber inscrito previamente la misma materia.

### 3.3 Gestión de inscritos

El profesor puede consultar las inscripciones de las materias asignadas y preparar las sesiones de evaluación.

La gestión de inscritos debe ofrecer:

- **Evaluar:** permite al profesor autorizado registrar o actualizar los puntajes teórico y práctico y las observaciones mientras el resultado no haya sido publicado.
- **Publicar:** permite únicamente al Director, Subdirector o superusuario hacer oficial un resultado completo. Un profesor puede evaluar, pero no publicar.
- **Ver:** aparece una vez publicado y presenta los puntajes, la calificación, el estado y las observaciones en modo solo lectura. Las casillas deben estar deshabilitadas para impedir modificaciones.

La administración puede:

- revisar inscritos;
- cancelar inscripciones con motivo;
- reasignar materias solo mediante una operación autorizada;
- generar listados para tribunales o jurados;
- marcar al estudiante como presentado o no presentado.

### 3.3.1 Resultado publicado

Una vez finalizadas la evaluación y la revisión, y publicado oficialmente el resultado, la inscripción permanece en el listado de **Inscripciones registradas**. En esa fila, la acción cambia de `Evaluar` a `Ver`; esta opción solo está disponible para resultados publicados.

Al seleccionar `Ver`, el Director, Subdirector, profesor autorizado y estudiante pueden consultar únicamente según su rol:

- puntaje teórico;
- puntaje práctico;
- puntaje final;
- nota `S, EE, A, I, D o T`;
- observaciones;
- estado de aprobación y publicación;

Los campos se muestran deshabilitados. No deben permitir escribir ni modificar notas u observaciones una vez publicado. La modificación posterior debe estar prohibida o requerir una operación excepcional totalmente autorizada y auditada.

Toda modificación, publicación o cambio de estado debe registrar responsable, fecha, acción y valor anterior cuando corresponda. La inscripción publicada no puede eliminarse como parte de una corrección normal ni debe desaparecer del historial académico.

El estudiante solo puede consultar sus propias inscripciones, resultados, certificaciones y trayectorias profesionales. No puede consultar resultados de otros estudiantes.

### 3.4 Evaluación

Cada examen puede registrar:

- prueba teórica;
- prueba práctica;
- puntaje teórico;
- puntaje práctico;
- puntaje final;
- observaciones;
- profesor evaluador;
- fecha de registro;
- estado de validación.

Los pesos teórico/práctico deben pertenecer a la configuración de la materia o convocatoria y no quedar duplicados en controladores o plantillas.

### 3.5 Calificaciones

Los ÉXTASIS utilizan la misma escala oficial que los TIMO, pero con exigencias más altas:

| Nota | Rango | Significado |
|---|---:|---|
| S | 95–100 | Sobresaliente |
| EE | 85–94 | Excede Expectativas |
| A | 70–84 | Aceptable |
| I | 60–69 | Insatisfactorio |
| D | 40–59 | Desagradable |
| T | 0–39 | Troll |

A, EE y S son notas aprobatorias, pero una profesión puede exigir más. Por ejemplo:

- Auror: Defensa Contra las Artes Oscuras, Encantamientos y Transformaciones con nota definida por la regulación académica;
- Sanador: Pociones, Herbología y Defensa Contra las Artes Oscuras;
- Profesor: dominio avanzado en su especialidad.

Cada requisito profesional debe modelarse como datos, no escribirse en vistas o plantillas.

### 3.6 Estados de aprobación

Para cada inscripción o resultado se deben distinguir:

- `PENDIENTE`;
- `APROBADO`;
- `REPROBADO`;
- `NO_PRESENTADO`;
- `ANULADO`.

El estudiante debe ser aprobado solo cuando existan puntuaciones válidas y se cumpla la nota mínima configurada.

La revisión de un profesor puede ser necesaria antes de publicar. No se debe permitir publicar resultados incompletos.

### 3.7 Certificación profesional

El sistema puede evaluar y mostrar posibles trayectorias profesionales sin asegurarlas de forma automática si se necesitan revisiones externas.

Una carrera sugerida debe mostrar:

- materias necesarias;
- nota mínima requerida;
- materias aprobadas;
- materias pendientes;
- estado global: elegible, pendiente o no elegible.

Después de publicar los resultados válidos se podrá generar:

- certificado digital de ÉXTASIS;
- historial académico;
- constancia por materia;
- recomendación profesional basada en datos académicos.

Los certificados no deben permitir modificaciones posteriores al resultado original.

### 3.8 Reportes

El director y los roles autorizados pueden consultar:

- convocatorias por año;
- cantidad de inscritos;
- presentes y ausentes;
- aprobados y reprobados;
- distribución `S, EE, A, I, D, T`;
- promedios por materia y casa;
- elegibilidad profesional;
- evolución histórica;
- estudiantes próximos a graduarse.

Los reportes deben usar datos persistidos y no cifras temporales del dashboard.

## 4. Permisos y roles

| Rol | Permisos |
|---|---|
| Director/Subdirector | Administrar convocatorias, evaluar si corresponde, validar y publicar resultados, consultar reportes y ver resultados publicados en modo solo lectura |
| Profesor | Consultar inscritos y evaluar únicamente sus materias asignadas; ver resultados publicados en modo solo lectura; no publicar |
| Jefe de Casa | Consultar el rendimiento de los estudiantes de su casa |
| Estudiante | Consultar solo sus inscripciones, resultados y certificaciones |
| Otros roles | Sin acceso administrativo salvo permisos explícitos |

Las vistas deben usar `login_required`, grupos o permisos Django y validaciones adicionales en los servicios. No basta con ocultar enlaces o botones.

## 5. Entidades sugeridas

- `ExamType` o configuración de tipo para ÉXTASIS;
- `ExamSession` para convocatoria;
- `ExamSubject` para materias evaluadas;
- `ExamRequirement` para requisitos TIMO y académicos;
- `ExamRegistration` para inscripción;
- `ExamResult` para puntajes y calificación;
- `ProfessionalPath` para una carrera o profesión;
- `ProfessionalRequirement` para materias y notas requeridas;
- `StudentCertification` para certificados generados;
- `ExamAuditLog` para auditoría;
- `ExamStatusHistory` para cambios de estado.

Las entidades pueden compartirse con TIMO si representan conceptos comunes. Evitar crear modelos separados para una misma inscripción o resultado con reglas inconsistentes.

## 6. Flujo principal

```text
Crear convocatoria ÉXTASIS
        ↓
Agregar materias y requisitos
        ↓
Validar habilitación TIMO
        ↓
Abrir período de inscripción
        ↓
Estudiante selecciona materias
        ↓
Sistema valida requisitos
        ↓
Realizar examen teórico y práctico
        ↓
Profesor registra puntajes
        ↓
Sistema calcula la nota final
        ↓
Se valida el resultado
        ↓
Director o Subdirector publica el resultado
        ↓
Resultado publicado disponible mediante Ver en modo solo lectura
        ↓
Se evalúan las trayectorias profesionales
        ↓
Se genera el historial o certificado digital
```

## 7. Metodologías y principios obligatorios

El desarrollo seguirá:

- **DDD:** modelar convocatorias, inscripciones, resultados, requisitos y certificaciones como conceptos del dominio académico.
- **Clean Architecture:** mantener independiente la lógica de elegibilidad y aprobación de Django, plantillas y sistemas de persistencia.
- **Clean Code:** nombres expresivos, funciones pequeñas y responsabilidad única.
- **SOLID:** interfaces y servicios desacoplados para reglas que puedan cambiar.
- **Arquitectura modular:** separación entre modelos, servicios, controladores/vistas, formularios, plantillas, URLs, permisos y pruebas.
- **RBAC:** autorización por rol y permisos de Django.
- **TDD:** comenzar por reglas críticas y casos límite.
- **DRY:** reutilizar la escala común con TIMO y las reglas comunes de convocatorias.
- **KISS:** implementar primero el flujo académico necesario sin servicios distribuidos ni abstracciones innecesarias.
- **YAGNI:** no anticipar integraciones inexistentes; agregar profesionales, reportes avanzados o certificados de forma incremental.
- **Ciclo de revisión:** toda integración requiere Pull Request, revisión técnica y pruebas ejecutadas.

## 8. Separación recomendada

```text
Howarts_app/Howarts_app/
├── models/
│   └── exams.py
├── services/
│   └── extasis_service.py
├── controllers/
│   └── extasis_controller.py
├── forms/
│   └── extasis_forms.py
├── templates/
│   └── exámenes/
└── tests/
    └── test_extasis.py
```

La integración con TIMO debe hacerse mediante contratos o servicios definidos, no mediante consultas directas a campos internos sin reglas claras.

## 9. Pruebas mínimas

- estudiante de séptimo año puede inscribirse;
- estudiante fuera de séptimo año es rechazado;
- inscripción sin TIMO requerido es rechazada;
- inscripción duplicada es rechazada;
- profesor solo registra materias asignadas;
- profesor no autorizado es rechazado;
- puntajes fuera de `0–100` son rechazados;
- calificación intermedia del rango se calcula correctamente;
- una profesión se marca como elegible solo si todos sus requisitos se cumplen;
- los resultados incompletos no pueden publicarse;
- un estudiante solo consulta sus propios resultados;
- se impide modificar resultados publicados sin autorización;
- una modificación registra responsable y fecha;
- los certificados usan datos del resultado publicado;
- reportes muestran datos persistidos por año y materia.

Usar `django.test.TestCase` para pruebas Django y `SimpleTestCase` para lógica pura que no dependa de la base de datos.

## 10. Criterios de cierre

- convocatorias crean y mantienen materias y requisitos;
- inscripciones validan año, TIMO previo y requisitos profesionales;
- puntajes y calificaciones usan reglas centralizadas;
- resultados pasan por revisión y publicación;
- profesor, estudiante y administración tienen permisos distintos;
- cambios quedan registrados y son auditables;
- certificados no pueden alterar resultados históricos;
- reportes no usan datos ficticios;
- las migraciones son reproducibles;
- la interfaz distingue convocatorias, inscripciones, resultados y reportes;
- el módulo queda integrado en el dashboard según el rol.

## 11. Interfaz mínima

Se propone una sección ÉXTASIS dentro del dashboard con:

- listado de convocatorias;
- detalle de materias;
- formulario de inscripción;
- listado de inscritos para profesores;
- formulario de resultados;
- historial del estudiante;
- validación y publicación;
- reportes académicos;
- generador de certificados;
- mensajes claros de elegibilidad y rechazo.

La interfaz debe ser responsive, accesible y mantener el tema Hogwarts del proyecto.

## 12. Convención Git

La rama será `feature/examenes-timo-extasis` y debe desarrollarse desde `devops`.

El Pull Request debe:

- usar título `[exámenes] descripción breve`;
- indicar cambios TIMO y ÉXTASIS por separado;
- mencionar dependencias académicas;
- incluir migraciones y pruebas;
- describir permisos modificados;
- adjuntar evidencia de ejecución local;
- actualizar estos documentos si cambia una regla de negocio.