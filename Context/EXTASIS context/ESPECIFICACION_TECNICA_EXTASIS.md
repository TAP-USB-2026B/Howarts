# Especificación técnica — Exámenes ÉXTASIS

## 1. Propósito

Implementar el módulo ÉXTASIS como una extensión del dominio académico existente, integrado con autenticación, perfiles, casas, TIMO, materias, profesores, historial y dashboard sin modificar el flujo de login.

Base funcional: `EP-EXT-01` a `EP-EXT-07`.

## 2. Arquitectura objetivo

El módulo debe mantener separados:

- modelos y migraciones;
- dominio de elegibilidad y aprobación;
- servicios de integración con TIMO;
- controladores o vistas;
- formularios;
- permisos;
- plantillas;
- pruebas;
- generación de certificados.

Ruta sugerida:

```text
Howarts_app/Howarts_app/
├── models/exams.py
├── services/extasis_service.py
├── controllers/extasis_controller.py
├── forms/extasis_forms.py
├── templates/examenes/extasis/
└── tests/test_extasis.py
```

## 3. Modelo de datos

### Entidades mínimas

- `ExamType`: configuración ÉXTASIS.
- `ExamSession`: convocatoria ÉXTASIS.
- `ExamSubject`: materia evaluada.
- `ExamRequirement`: requisitos TIMO y académicos.
- `ExamRegistration`: inscripción.
- `ExamResult`: puntajes y calificación.
- `ProfessionalPath`: profesión o trayectoria.
- `ProfessionalRequirement`: materias y notas mínimas.
- `StudentCertification`: certificado generado.
- `ExamAuditLog`: auditoría.
- `ExamStatusHistory`: estados históricos.

Se recomienda compartir entidades comunes con TIMO mediante configuración de tipo de examen, evitando modelos duplicados para una misma inscripción o resultado.

### Requisitos de persistencia

- relaciones por identificadores Django;
- unicidad de inscripción por estudiante, convocatoria y materia;
- índices por año, estudiante, materia y estado;
- restricciones para puntajes en `0–100`;
- migraciones reproducibles;
- registro de responsable y fecha;
- certificado vinculado al resultado publicado.

## 4. Estados

### Convocatoria

`BORRADOR`, `ABIERTA`, `CERRADA`, `EN_EVALUACION`, `PUBLICADA`, `ANULADA`.

### Inscripción

`INSCRITO`, `CANCELADO`, `PRESENTADO`, `NO_PRESENTADO`, `ANULADO`.

### Resultado

`PENDIENTE`, `APROBADO`, `REPROBADO`, `NO_PRESENTADO`, `ANULADO`.

### Elegibilidad profesional

`elegible`, `pendiente`, `no elegible`.

## 5. Escala oficial

| Nota | Puntaje | Aprueba |
|---|---:|---|
| S | 95–100 | Sí |
| EE | 85–94 | Sí |
| A | 70–84 | Sí |
| I | 60–69 | No |
| D | 40–59 | No |
| T | 0–39 | No |

Una profesión puede exigir una nota mayor que la mínima general.

## 6. Casos de uso

### 6.1 Crear convocatoria

Entradas:

- año académico;
- apertura y cierre de inscripción;
- fecha y modalidad;
- materias;
- requisitos;
- fecha de publicación.

Validaciones:

- personal autorizado;
- fechas coherentes;
- requisitos configurados;
- estado inicial `BORRADOR`.

### 6.2 Validar inscripción

La inscripción requiere:

- perfil activo de estudiante;
- séptimo año;
- materia disponible;
- convocatoria activa;
- período vigente;
- habilitación TIMO requerida;
- ausencia de duplicidad;
- requisitos adicionales por materia o carrera.

Cada rechazo debe conservar un código o tipo específico de regla incumplida.

### 6.3 Registrar evaluación

- profesor asignado;
- puntaje teórico y práctico;
- pesos configurados;
- observaciones;
- profesor evaluador;
- fecha;
- estado de validación.

El puntaje fuera de `0–100` debe rechazarse. El peso no debe quedar duplicado en controladores o plantillas.

### 6.4 Aprobar resultado

Solo puede aprobarse si:

- existen puntuaciones válidas;
- la calificación alcanza el mínimo configurado;
- el estado no es `NO_PRESENTADO` ni `ANULADO`;
- la revisión necesaria fue completada.

### 6.5 Publicar

Antes de publicar:

- todos los resultados requeridos completos;
- revisión terminada;
- convocatoria en estado compatible;
- permiso de Director o Subdirector.

Después de publicar:

- evaluar trayectorias profesionales;
- actualizar historial;
- habilitar generación de constancias y certificados;
- registrar auditoría.

## 7. Trayectorias profesionales

Una trayectoria debe contener:

- nombre de profesión;
- materias necesarias;
- nota mínima por materia;
- materias aprobadas;
- materias pendientes;
- estado global.

Las reglas profesionales deben almacenarse como datos. La elegibilidad debe recalcularse únicamente con resultados publicados.

Ejemplos posibles:

- Auror: Defensa Contra las Artes Oscuras, Encantamientos y Transformaciones.
- Sanador: Pociones, Herbología y Defensa Contra las Artes Oscuras.
- Profesor: dominio avanzado de la especialidad.

Los valores finales deben ser regulados por datos académicos y no fijados en vistas.

## 8. Certificados

Un certificado debe:

- apuntar al resultado publicado;
- contener datos académicos reproducibles;
- conservarse como documento académico;
- impedir modificación posterior del resultado original;
- registrar quién y cuándo lo generó.

No se admite edición manual de calificaciones.

## 9. Permisos

- Director/Subdirector: convocatorias, publicación y reportes.
- Profesor: inscritos y resultados solo de materias asignadas.
- Jefe de Casa: rendimiento de estudiantes de su casa.
- Estudiante: inscripciones, resultados y certificaciones propios.
- Otros roles: sin acceso administrativo salvo permiso explícito.

Usar `login_required`, grupos o permisos Django y validaciones adicionales en servicios.

## 10. Reportes

Filtros y datos mínimos:

- convocatoria por año;
- inscritos;
- presentes y ausentes;
- aprobados y reprobados;
- distribución `S, EE, A, I, D, T`;
- promedios por materia y casa;
- elegibilidad profesional;
- evolución histórica;
- estudiantes próximos a graduarse.

Los reportes deben usar datos persistidos.

## 11. Pruebas

Usar `django.test.TestCase` y `SimpleTestCase`.

Cobertura mínima:

- inscripción de séptimo año;
- rechazo fuera de séptimo año;
- rechazo sin TIMO requerido;
- inscripción duplicada;
- profesor autorizado y no autorizado;
- puntajes fuera de rango;
- todos los rangos de nota;
- elegibilidad profesional total;
- pendientes y no elegibles;
- prohibición de publicación incompleta;
- consulta privada del estudiante;
- modificación publicada sin autorización;
- auditoría de responsable y fecha;
- certificado basado en datos publicados;
- reportes persistidos por año y materia.

## 12. Criterios de cierre

- convocatorias administran materias y requisitos;
- inscripción valida séptimo año, TIMO y requisitos;
- puntuaciones y notas están centralizadas;
- resultados pasan revisión y publicación;
- permisos por rol están activos;
- cambios quedan auditados;
- certificados no modifican resultados históricos;
- reportes usan datos persistidos;
- migraciones son reproducibles;
- dashboard distingue convocatorias, inscripciones, resultados y reportes.

## 13. Integración con TIMO

ÉXTASIS debe consultar la habilitación TIMO mediante contratos o servicios definidos. No debe leer directamente campos internos ni duplicar reglas de aprobación TIMO.
