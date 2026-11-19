# Módulo 12 — Requerimientos: Dashboard, reportes y analítica

## Ficha

| Campo | Valor |
|---|---|
| App Django | `dashboard` |
| Responsable (P) | cpvpiedrahita-sudo |
| Colaborador (C) | dmunevar18-ops |
| Fase | MVP (Fase 1 — "Dashboard principal"); analítica avanzada en Fase 3 |
| Orden de integración | 8 |

---

## Situación actual

`Howarts_app/views.py::dashboard` muestra cifras fijas en la plantilla (1,248 estudiantes, 86 eventos, 24 mensajes) y una Copa de las Casas con puntos quemados en el código (`standings`). Todos los roles ven las mismas tarjetas. Este módulo reemplaza ese contenido por datos calculados desde los módulos reales.

---

## Requerimientos funcionales

### RF-DASH-01 — Panel según el rol
El sistema DEBE mostrar a cada usuario autenticado un panel con los indicadores y gráficas que corresponden a su rol (director, subdirector, profesor, jefe_casa, prefecto, bibliotecario, conserje, enfermero, estudiante).

### RF-DASH-02 — Indicadores calculados desde datos persistidos
Cada indicador DEBE calcularse a partir de los modelos del módulo de origen. El sistema NO DEBE mostrar valores escritos a mano en plantillas o vistas.

### RF-DASH-03 — Módulos no disponibles
Si el módulo de origen de un indicador no está instalado o aún no tiene datos, el indicador DEBE mostrarse como "Sin datos" en lugar de un número.

### RF-DASH-04 — Copa de las Casas
El panel DEBE mostrar la clasificación de la Copa de las Casas calculada desde los puntos persistidos del Módulo 5, ordenada de mayor a menor.

### RF-DASH-05 — Estudiantes por casa
El panel DEBE mostrar el número de estudiantes activos por casa, calculado desde `StudentProfile`.

### RF-DASH-06 — Gráficas con Chart.js
El sistema DEBE ofrecer gráficas (barras, torta/dona, líneas) alimentadas por endpoints JSON del propio módulo.

### RF-DASH-07 — Filtro por periodo
Los indicadores y gráficas que dependen de fechas DEBEN poder filtrarse por un rango "desde/hasta". Por defecto se usa el año en curso.

### RF-DASH-08 — Filtro por casa
Director, Subdirector y Profesor DEBEN poder filtrar por casa. El Jefe de Casa, el Prefecto y el Estudiante ven siempre su propia casa, sin poder cambiarla.

### RF-DASH-09 — Reportes exportables
Los roles autorizados DEBEN poder descargar en CSV los reportes de su alcance, aplicando los filtros activos.

### RF-DASH-10 — Resumen de módulos accesibles
El panel DEBE seguir mostrando los accesos a los módulos del rol (lista `ROLE_DATA[rol]['modules']`).

---

## Requerimientos no funcionales

### RNF-DASH-01 — Sesión obligatoria
Todas las vistas y endpoints del módulo requieren sesión activa; un anónimo es redirigido al login (vistas HTML) o recibe 302 al login (endpoints JSON/CSV).

### RNF-DASH-02 — Alcance por rol validado en servidor
Un usuario NO DEBE poder obtener, ni por URL ni por parámetros, indicadores, gráficas o reportes fuera del alcance de su rol. La validación se hace en el servidor; responder 403 cuando se pida un recurso no permitido.

### RNF-DASH-03 — Privacidad de datos médicos
Los datos del Módulo 8 (Enfermería) solo se muestran como totales agregados y solo a `enfermero` y `director`. Nunca se muestra información médica individual en el dashboard.

### RNF-DASH-04 — Bajo acoplamiento
El dashboard NO DEBE importar modelos de otros módulos al cargar el proyecto. El acceso se hace con `django.apps.apps.is_installed()` / `apps.get_model()` dentro de cada proveedor, para que el proyecto funcione aunque falte un módulo.

### RNF-DASH-05 — Rendimiento
Cada indicador se resuelve con consultas agregadas (`count`, `annotate`, `aggregate`), sin recorrer registros en Python. Meta: el panel completo carga con menos de 25 consultas SQL.

### RNF-DASH-06 — Sin datos ficticios en producción
No se permiten valores de ejemplo en código de producción. Los datos de prueba solo existen en pruebas automatizadas o en comandos `seed_*` de desarrollo.

### RNF-DASH-07 — Login intacto
El módulo NO modifica `login_view`, `logout_view` ni `ROLE_DATA`. La URL con nombre `dashboard` se conserva para que el redireccionamiento tras el login siga funcionando.

---

## Indicadores por rol (MVP)

| Rol | Indicadores | Gráficas |
|---|---|---|
| director / subdirector | Estudiantes activos, estudiantes por casa, Copa de las Casas, préstamos activos y vencidos, eventos del periodo, mensajes sin leer | Puntos por casa (barras), estudiantes por casa (dona), préstamos por mes (líneas) |
| profesor | Mis cursos, asistencia promedio, promedio de calificaciones, solicitudes de sección restringida pendientes | Calificaciones promedio por curso (barras) |
| jefe_casa | Estudiantes de mi casa, puntos de mi casa y posición en la Copa | Puntos por casa (barras, resaltando la propia) |
| prefecto | Estudiantes de mi casa, puntos de mi casa, reportes disciplinarios del periodo | Puntos por casa (barras) |
| bibliotecario | Préstamos activos, préstamos vencidos, reservas activas, multas pendientes | Préstamos por mes (líneas) |
| conserje | Incidencias abiertas, mantenimientos pendientes, eventos próximos | Incidencias por mes (líneas) |
| enfermero | Atenciones del periodo, citas pendientes (solo totales) | Atenciones por mes (líneas) |
| estudiante | Mi casa y su posición, mis préstamos activos, mis multas pendientes, próximos eventos | Puntos por casa (barras, resaltando la propia) |

*Además, el Director ve el agregado de enfermería (solo totales); el Subdirector no (RNF-DASH-03).*

---

## Reportes CSV (MVP)

| Reporte | Roles | Origen |
|---|---|---|
| Estudiantes por casa | director, subdirector, jefe_casa (solo su casa) | `StudentProfile` |
| Copa de las Casas | director, subdirector, jefe_casa, profesor | Módulo 5 |
| Préstamos de biblioteca | director, subdirector, bibliotecario | Módulo 6 |
| Sección restringida (préstamos con autorización) | director, subdirector, bibliotecario | Módulo 6 |

Reportes académicos (rendimiento, TIMO, ÉXTASIS), deportivos y disciplinarios (sección 19 de `especificacion.md`) se agregan cuando sus módulos estén integrados.

---

## Preguntas abiertas

1. ¿El dashboard reemplaza la vista actual en `/dashboard/` o vive en otra URL? *(Propuesta: reemplaza `/dashboard/`, conservando el nombre de URL `dashboard`.)*
2. ¿Se necesita exportar en PDF además de CSV? *(Propuesta: CSV en MVP; PDF en Fase 3.)*
3. ¿Los roles Capitán y Jugador de Quidditch tendrán grupo propio? Hoy no existen en `ROLE_DATA`.
4. ¿El periodo por defecto es el año calendario o el año escolar (septiembre–junio)?
