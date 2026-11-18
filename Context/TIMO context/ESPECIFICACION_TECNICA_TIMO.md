# Especificación técnica — Exámenes TIMO

## 1. Propósito

Implementar el módulo TIMO como parte de la aplicación Django existente, integrándolo con autenticación, perfiles de estudiantes, casas, materias, cursos, ÉXTASIS y dashboard sin crear otro sistema de autenticación.

Base funcional: `EP-TIMO-01` a `EP-TIMO-06`.

## 2. Arquitectura objetivo

Separar:

- modelos y migraciones;
- reglas de dominio y servicios;
- formularios y validación HTTP;
- controladores o vistas;
- permisos y RBAC;
- plantillas y URLs;
- pruebas unitarias e integración.

Ruta sugerida:

```text
Howarts_app/Howarts_app/
├── models/exams.py
├── services/timo_service.py
├── controllers/timo_controller.py
├── forms/timo_forms.py
├── templates/examenes/timo/
└── tests/test_timo.py
```

## 3. Modelo de datos

### Entidades mínimas

- `ExamType`: tipo TIMO.
- `ExamSession`: convocatoria anual.
- `ExamSubject`: materia evaluada dentro de una convocatoria.
- `ExamRequirement`: prerrequisitos y nota mínima.
- `ExamRegistration`: inscripción del estudiante.
- `ExamResult`: puntajes y calificación.
- `SubjectEligibility`: habilitación para nivel avanzado.
- `ExamStatusHistory`: estados históricos.
- `ExamAuditLog`: auditoría de operaciones.

Las entidades pueden compartirse con ÉXTASIS mediante una configuración común de examen.

### Reglas de persistencia

- claves foráneas hacia convocatorias, estudiantes, materias y profesores;
- restricción de unicidad para inscripción por estudiante, convocatoria y materia;
- índices en año académico, estudiante, materia y estado;
- migraciones reproducibles;
- borrado lógico o cambio de estado para datos académicos;
- resultados publicados inmutables salvo operación autorizada y auditada.

## 4. Estados

### Convocatoria

`BORRADOR`, `ABIERTA`, `CERRADA`, `EN_EVALUACION`, `PUBLICADA`, `ANULADA`.

### Inscripción

`INSCRITO`, `CANCELADO`, `PRESENTADO`, `NO_PRESENTADO`, `ANULADO`.

### Habilitación

`HABILITADO`, `NO_HABILITADO`, `PENDIENTE`.

## 5. Escala oficial

| Nota | Puntaje | Aprueba |
|---|---:|---|
| S | 95–100 | Sí |
| EE | 85–94 | Sí |
| A | 70–84 | Sí |
| I | 60–69 | No |
| D | 40–59 | No |
| T | 0–39 | No |

La conversión debe resolverse mediante una función de dominio o servicio único.

## 6. Casos de uso

### 6.1 Crear convocatoria

Entradas:

- año académico;
- fechas de inscripción, evaluación y publicación;
- materias;
- estado inicial.

Validaciones:

- usuario autorizado;
- fechas coherentes;
- convocatoria inexistente o no duplicada;
- creación como `BORRADOR`.

Salida:

- convocatoria creada;
- evento de auditoría.

### 6.2 Inscribir estudiante

Validaciones obligatorias:

- perfil activo de estudiante;
- estudiante en quinto año;
- materia incluida en convocatoria;
- convocatoria activa;
- período vigente;
- requisitos académicos previos;
- ausencia de inscripción duplicada.

Los errores deben ser tipados o identificables, no mensajes genéricos.

### 6.3 Registrar resultado

Validaciones:

- profesor asignado;
- inscripción válida;
- puntajes numéricos entre `0` y `100`;
- pesos teórico/práctico configurados;
- resultado no publicado o modificación autorizada.

Cálculo:

1. validar puntuaciones;
2. aplicar pesos configurados;
3. obtener puntaje final;
4. convertir a escala oficial;
5. conservar responsable y fecha.

### 6.4 Publicar

Antes de publicar:

- resultado completo;
- revisión completada;
- convocatoria en estado compatible;
- permiso del Director o Subdirector.

Al publicar:

- persistir el estado oficial;
- calcular habilitaciones;
- generar historial;
- registrar auditoría.

## 7. Permisos

- Director/Subdirector: CRUD de convocatorias, publicación y reportes globales.
- Profesor: consultar inscritos y registrar resultados de materias asignadas.
- Jefe de departamento: consultar asignaturas bajo responsabilidad.
- Estudiante: inscripciones y resultados propios.
- Otros roles: sin acceso administrativo salvo permiso explícito.

Toda vista privada debe usar `login_required`, permisos Django y validaciones adicionales en servicios.

## 8. Interfaces mínimas

- listado y detalle de convocatorias;
- formulario de inscripción;
- listado de inscritos por profesor;
- formulario de puntajes;
- revisión y publicación;
- consulta de resultados propios;
- reportes por filtros académicos;
- certificado opcional.

## 9. Pruebas

Usar `django.test.TestCase` y `SimpleTestCase` para reglas puras.

Cobertura mínima:

- inscripción de estudiante de quinto año;
- rechazo fuera de quinto año;
- materia no disponible;
- inscripción duplicada;
- seis rangos de calificación;
- puntajes fuera de rango;
- habilitación por nota mínima;
- profesor autorizado y no autorizado;
- consulta privada del estudiante;
- publicación auditada;
- prevención de modificaciones no autorizadas;
- reportes por año, materia y casa.

## 10. Criterios de cierre

- las reglas críticas están probadas;
- las migraciones son reproducibles;
- las inscripciones validan elegibilidad;
- profesores solo modifican asignaturas asignadas;
- resultados pasan revisión y publicación;
- toda modificación queda auditada;
- estudiantes no ven resultados ajenos;
- reportes usan datos persistidos;
- el módulo se integra al dashboard según rol.

## 11. Dependencias académicas

TIMO debe exponer contratos claros a ÉXTASIS para determinar si una materia fue aprobada y si existe la habilitación previa necesaria.
