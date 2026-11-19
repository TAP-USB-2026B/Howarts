# Plan de módulos y ramas — SIG-Hogwarts

## Propósito

Este documento divide el Sistema Integral de Gestión de Hogwarts en módulos entregables. La división se basa en `Context/especificacion.md`, `Context/entorno.md`, `Context/usuarios.md`, el `README.md` y los roles actualmente definidos en `Howarts_app/Howarts_app/views.py`.

El proyecto se implementará como un monolito modular Django. Cada módulo debe mantener separadas sus responsabilidades de dominio, modelos, vistas/controladores, URLs, plantillas, permisos, pruebas y migraciones.

## Flujo de ramas

`devops` es la rama base de integración y la rama de la que se crean todas las ramas de módulo. `Orteqk`, como líder del proyecto, coordina la creación de ramas y asigna las responsabilidades dentro del grupo.

```text
devops
├── feature/portal-publico-casas
├── feature/estudiantes-profesores
├── feature/academico
├── feature/puntos-copa-casas
├── feature/biblioteca
├── feature/quidditch
├── feature/enfermeria
├── feature/conserjeria-instalaciones
├── feature/eventos-comunicaciones
├── feature/admisiones
└── feature/reportes-dashboard
```

Reglas:

1. El desarrollador responsable crea la rama desde `devops`:

   ```bash
   git switch devops
   git pull origin devops
   git switch -c feature/<modulo>
   git push -u origin feature/<modulo>
   ```

2. Una rama puede tener una o varias personas asignadas, pero solo debe atender un módulo.
3. Los cambios se integran mediante Pull Request hacia `devops`; no se hace push directo a `devops` ni a `main`.
4. El PR debe incluir pruebas, migraciones y actualización de documentación cuando corresponda.
5. Antes de solicitar revisión, la rama debe actualizarse con la versión vigente de `devops` y resolver conflictos localmente.
6. `main` recibe únicamente versiones estabilizadas desde `devops`.

## Gobernanza y equipo activo

`Orteqk` es el líder del proyecto. Sus responsabilidades son:

- asignar responsables principales y colaboradores de cada módulo;
- validar prioridades, alcance y dependencias;
- coordinar revisiones y aprobación funcional de los Pull Requests;
- mantener informado al equipo sobre cambios de dirección.

`eliecermesias` participa como observador técnico y apoyo de escalamiento, conocido dentro del proyecto como **el ojo de Dios**. No asigna tareas ni dirige el trabajo diario; interviene cuando se necesita para revisar riesgos, resolver bloqueos, apoyar la integración o tomar decisiones técnicas excepcionales.

La asignación concreta de desarrolladores la realiza `Orteqk` y puede modificarse según disponibilidad y avance:

| Usuario | Función sugerida |
|---|---|
| `eliecermesias` | Observador técnico, apoyo de escalamiento y revisión cuando sea necesario |
| `AleSalTovar` | Desarrollo de módulo |
| `kynalil` | Desarrollo de módulo |
| `Im-Samuel` | Desarrollo de módulo |
| `Es-moran` | Desarrollo de módulo |
| `Fernanda32k` | Desarrollo de módulo |
| `cccpxd` | Desarrollo de módulo |
| `JuanFelipeRodriguezCastro` | Desarrollo de módulo |
| `jjpp-2007` | Desarrollo de módulo |
| `violetav248` | Desarrollo de módulo |
| `dmunevar18-ops` | Desarrollo de módulo |
| `Orteqk` | Líder del proyecto y asignación de responsabilidades |
| `yexvez` | Desarrollo de módulo |
| `JuanRM0421` | Desarrollo de módulo |
| `cpvpiedrahita-sudo` | Desarrollo de módulo |
| `Jhonwawe` | Desarrollo de módulo |

Una misma persona puede participar en varios módulos, pero cada PR debe tener un responsable principal.

## Alcance funcional

## Capacidades existentes

La autenticación y el control de acceso no forman parte de los módulos pendientes. Ya existen en el proyecto mediante `login_view`, `logout_view`, `ROLE_DATA`, grupos Django, migraciones de usuarios y protección de la ruta del dashboard.

Los módulos nuevos deben reutilizar esta base y declarar los permisos adicionales que necesiten. No deben crear otro sistema de autenticación ni modificar el flujo de login sin una decisión técnica específica.

## Módulos pendientes

### 1. Portal público y casas

- **Rama:** `feature/portal-publico-casas`
- **Responsables sugeridos:** `Fernanda32k`, `violetav248`
- **Dependencia:** plataforma base para el enlace de inicio de sesión; puede comenzar en paralelo con datos estáticos.
- **Incluye:** landing, historia, fundadores, presentación de casas, vida académica, deportes, noticias, contacto y páginas de detalle de cada casa.
- **Base existente:** `landing.html`, `house_detail.html`, `HOUSE_DATA`, CSS e imágenes de `static/`.
- **Criterios de cierre:** diseño responsive, navegación funcional, contenido en español e inglés donde corresponda y accesibilidad básica.

### 2. Estudiantes y profesores

- **Rama:** `feature/estudiantes-profesores`
- **Responsables sugeridos:** `kynalil`, `JuanFelipeRodriguezCastro`
- **Dependencia:** capacidades existentes de autenticación y RBAC.
- **Incluye:** perfiles, datos personales, casa, año académico, estado, profesores, jefes de casa y relaciones entre estudiantes y docentes.
- **Base existente:** `StudentProfile`, migraciones `0002_studentprofile.py` y `0003_house_student_examples.py`.
- **Criterios de cierre:** CRUD protegido por rol, validaciones, filtros por casa/año y migraciones reproducibles.

### 3. Gestión académica

- **Rama:** `feature/academico`
- **Responsables sugeridos:** `Es-moran`, `JuanRM0421`
- **Dependencia:** estudiantes y profesores.
- **Incluye:** materias, horarios, cursos, asignación de docentes, asistencia, calificaciones, plan de siete años y seguimiento académico.
- **Criterios de cierre:** un profesor puede administrar sus cursos; un estudiante puede consultar materias, horario y calificaciones; los permisos impiden editar información ajena.

### 4. Exámenes TIMO y ÉXTASIS

- **Rama:** `feature/examenes-timo-extasis`
- **Responsables sugeridos:** `jjpp-2007`, `yexvez`
- **Dependencia:** gestión académica.
- **Incluye:** convocatorias, materias evaluadas, inscripción, resultados, estados de aprobación y reportes.
- **Criterios de cierre:** registro de resultados con auditoría y consulta por estudiante, curso y año.

### 5. Puntos y Copa de las Casas

- **Rama:** `feature/puntos-copa-casas`
- **Responsables sugeridos:** `cccpxd`, `Orteqk`
- **Dependencia:** estudiantes, casas y RBAC.
- **Incluye:** otorgamiento y descuento de puntos, motivo, responsable, historial, clasificación y cierre de la Copa de las Casas.
- **Base existente:** clasificación temporal en `dashboard` y datos de casas en `views.py`.
- **Criterios de cierre:** solo los roles autorizados modifican puntos; toda modificación queda registrada; la clasificación se calcula desde datos persistidos.

### 6. Biblioteca y sección restringida

- **Rama:** `feature/biblioteca`
- **Responsables sugeridos:** `dmunevar18-ops`, `cpvpiedrahita-sudo`
- **Dependencia:** estudiantes y permisos existentes.
- **Incluye:** catálogo, autores, ejemplares, préstamos, devoluciones, reservas, multas y sección restringida.
- **Criterios de cierre:** control de disponibilidad, permisos del Bibliotecario y registro de operaciones.

### 7. Quidditch y actividades deportivas

- **Rama:** `feature/quidditch`
- **Responsables sugeridos:** `Im-Samuel`, `Jhonwawe`
- **Dependencia:** estudiantes, casas y eventos.
- **Incluye:** equipos, jugadores, capitanes, posiciones, entrenamientos, partidos, resultados y puntos deportivos.
- **Criterios de cierre:** inscripción controlada por casa, gestión exclusiva del Capitán y calendario de partidos consultable.

### 8. Enfermería y atención médica

- **Rama:** `feature/enfermeria`
- **Responsables sugeridos:** `AleSalTovar`, `yexvez`
- **Dependencia:** estudiantes y permisos existentes.
- **Incluye:** historia médica, citas, atención, incapacidades, medicamentos y reportes para el Enfermero.
- **Criterios de cierre:** información médica restringida, trazabilidad de atenciones y no exposición en vistas de estudiantes no autorizados.

### 9. Conserjería, instalaciones y disciplina

- **Rama:** `feature/conserjeria-instalaciones`
- **Responsables sugeridos:** `Es-moran`, `JuanRM0421`
- **Dependencia:** permisos existentes, estudiantes y eventos.
- **Incluye:** instalaciones, incidencias, mantenimiento, vigilancia, reportes disciplinarios y seguimiento de casos.
- **Criterios de cierre:** Prefecto y Conserje gestionan únicamente sus funciones; Director y Subdirector consultan reportes globales.

### 10. Eventos, ceremonias y comunicaciones por lechuzas

- **Rama:** `feature/eventos-comunicaciones`
- **Responsables sugeridos:** `Fernanda32k`, `Orteqk`, `violetav248`
- **Dependencia:** perfiles y permisos existentes.
- **Incluye:** calendario escolar, ceremonias, anuncios, destinatarios, mensajes internos y estados de lectura.
- **Criterios de cierre:** eventos con permisos por rol, comunicaciones dirigidas y registro de fecha, autor y destinatarios.

### 11. Admisiones

- **Rama:** `feature/admisiones`
- **Responsables sugeridos:** `kynalil`, `Jhonwawe`
- **Asignación vigente:** `cccpxd` (principal), `Orteqk` y `Jhonwawe` (colaboradores).
- **Dependencia:** portal público y estudiantes.
- **Incluye:** solicitudes de ingreso, datos del aspirante, documentación, revisión, aprobación, asignación de año y casa.
- **Criterios de cierre:** flujo de solicitud a matrícula con estados, validaciones y acceso diferenciado para aspirante y personal administrativo.
- **Documentación del módulo:** [`admisiones/README.md`](admisiones/README.md) — épicas, historias, especificación, issues y tablero.

### 12. Dashboard, reportes y analítica

- **Rama:** `feature/reportes-dashboard`
- **Responsables sugeridos:** `cpvpiedrahita-sudo`, `jjpp-2007`
- **Dependencia:** módulos de estudiantes, académico, puntos, biblioteca, Quidditch y eventos.
- **Incluye:** dashboard por rol, indicadores, gráficas con Chart.js, reportes exportables y resumen de la Copa de las Casas.
- **Base existente:** `dashboard.html`, `dashboard.css`, `ROLE_DATA` y `standings` temporal.
- **Criterios de cierre:** datos calculados desde módulos reales, filtros por periodo/casa y ausencia de datos ficticios en producción.

### 13. DevOps, calidad y despliegue

- **Rama:** `devops`
- **Responsable:** `Orteqk`, con apoyo de `eliecermesias` cuando sea necesario
- **Dependencia:** transversal; no es una rama de funcionalidad.
- **Incluye:** configuración de entornos, PostgreSQL, variables secretas, Redis/Celery, CI, pruebas, linting, migraciones, respaldo y despliegue.
- **Criterios de cierre:** pipeline ejecutable, revisión automática de pruebas, configuración documentada y secretos fuera del repositorio. Los bloqueos técnicos o riesgos de integración pueden escalarse a `eliecermesias`.

## Orden recomendado de integración

1. Estudiantes y profesores.
2. Portal público y casas.
3. Gestión académica.
4. Puntos y Copa de las Casas.
5. Biblioteca, Quidditch, Enfermería, Conserjería y Admisiones.
6. Eventos y comunicaciones.
7. Exámenes TIMO y ÉXTASIS.
8. Dashboard, reportes y analítica.
9. Estabilización y publicación de `main`.

Los módulos del mismo nivel pueden desarrollarse en paralelo si sus modelos compartidos y contratos de integración se acuerdan antes de crear migraciones.

## Contrato mínimo de cada módulo

Cada PR debe incluir:

- descripción del objetivo y alcance;
- modelos y migraciones, si aplica;
- URLs, vistas/controladores y plantillas;
- permisos y roles afectados;
- pruebas automatizadas;
- datos de ejemplo solo si son necesarios para desarrollo;
- documentación de configuración;
- evidencia de ejecución local;
- actualización de este documento si cambia una dependencia o responsabilidad.

## Convención de Pull Request

```text
[modulo] descripción breve
```

La descripción debe indicar:

- rama origen y destino (`feature/<modulo>` → `devops`);
- responsables;
- dependencias;
- cambios realizados;
- pruebas ejecutadas;
- migraciones incluidas;
- riesgos o tareas pendientes.

