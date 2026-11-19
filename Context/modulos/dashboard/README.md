# Módulo 12 — Dashboard, reportes y analítica

| Campo | Valor |
|---|---|
| Rama | `feature/reportes-dashboard` |
| App Django | `dashboard` |
| Responsable (P) | cpvpiedrahita-sudo *(pendiente de confirmación de Orteqk; reemplaza a Jacobo Bejarano, que no tiene acceso al repositorio)* |
| Colaborador (C) | dmunevar18-ops |
| Orden de integración | 8 (último módulo funcional) |
| Dependencia | Estudiantes, académico, puntos, biblioteca, Quidditch y eventos |

## Reparto de trabajo

| Persona | Parte |
|---|---|
| cpvpiedrahita-sudo | Backend: app `dashboard`, proveedores de indicadores, panel por rol, filtros, endpoints JSON, reportes CSV, pruebas |
| dmunevar18-ops | Frontend: plantillas por rol, tarjetas de indicadores, gráficas Chart.js, interfaz de filtros y reportes |

## Estructura

```
Context/modulos/dashboard/
├── README.md                        ← este archivo
├── 1-requerimientos.md              ← RF-DASH-01..10, RNF-DASH-01..07
└── 2-epicas-historias-usuario.md    ← EP-DASH-01..05

openspec/changes/agregar-modulo-dashboard/
├── proposal.md
├── design.md
├── tasks.md
└── specs/dashboard/
    ├── panel-por-rol/spec.md
    ├── indicadores/spec.md
    ├── graficas/spec.md
    ├── filtros/spec.md
    ├── reportes/spec.md
    └── control-acceso/spec.md
```

## Trazabilidad épicas → specs

| Épica | Spec de capacidad |
|---|---|
| EP-DASH-01 Panel por rol | `panel-por-rol` |
| EP-DASH-02 Indicadores desde módulos reales | `indicadores` |
| EP-DASH-03 Gráficas | `graficas` |
| EP-DASH-04 Filtros por periodo y casa | `filtros` |
| EP-DASH-05 Reportes exportables | `reportes` |
| Transversal | `control-acceso` |

## Dependencias abiertas

| ID | Descripción | Módulo origen |
|---|---|---|
| DEP-DASH-01 | Modelo de puntos persistidos para la Copa de las Casas | Módulo 5 — Puntos y Copa |
| DEP-DASH-02 | Casa asignada al Jefe de Casa | Módulo 2 — Estudiantes y profesores |
| DEP-DASH-03 | Cursos, asistencia y calificaciones del profesor | Módulo 3 — Gestión académica |
| DEP-DASH-04 | Modelos `Prestamo`, `Ejemplar`, `Multa` (ya especificados en su rama) | Módulo 6 — Biblioteca |
| DEP-DASH-05 | Partidos y resultados | Módulo 7 — Quidditch |
| DEP-DASH-06 | Eventos con fecha | Módulo 10 — Eventos y comunicaciones |
| DEP-DASH-07 | Mensajes (lechuzas) no leídos por usuario | Módulo 10 — Eventos y comunicaciones |

Mientras una dependencia no esté integrada en `devops`, su proveedor responde **"Sin datos"**; el dashboard nunca muestra cifras inventadas.

## Cómo probar el módulo

```bash
cd Howarts_app
python manage.py migrate
python manage.py test dashboard        # 27 pruebas
python manage.py runserver
```

Entrar en `http://127.0.0.1:8000/login/` con `director@howarts.edu.uk`, `bibliotecario@howarts.edu.uk` o `estudiante.ravenclaw@howarts.edu.uk` (contraseña `12345678`) y comparar los paneles.

| URL | Qué hace |
|---|---|
| `/dashboard/` | Panel del rol (filtros `?desde=AAAA-MM-DD&hasta=AAAA-MM-DD&casa=slytherin`) |
| `/dashboard/api/graficas/<proveedor>/<grafica>/` | JSON para Chart.js |
| `/dashboard/reportes/<proveedor>/<reporte>.csv` | Reporte CSV (UTF-8 con BOM, separador `;`) |

## Cómo conecta su módulo cada equipo

1. Abrir `dashboard/providers/pendientes.py` (o `biblioteca.py`) y buscar la clase de su módulo.
2. Confirmar que `app_label` coincide con el nombre de su app Django.
3. Agregar los métodos `indicador_<clave>(self, ctx)`, `grafica_<clave>(self, ctx)` o `reporte_<clave>(self, ctx)`. Obtener modelos con `self.modelo('NombreModelo')`, nunca con `import` al inicio del archivo.
4. Respetar el contexto: `ctx.casa` (filtrar por casa si no es `None`), `ctx.desde`/`ctx.hasta` (periodo) y `ctx.es_personal` (el estudiante solo ve sus registros).
5. Devolver `None` cuando no haya datos. Nunca devolver cifras de ejemplo.
6. Para mostrar algo nuevo en un panel, agregar su clave en `dashboard/roles.py → WIDGETS_POR_ROL`.
7. Agregar una prueba en `dashboard/tests/`.

`providers/biblioteca.py` ya está implementado contra los modelos del spec `agregar-modulo-biblioteca` y se activa solo cuando la app `biblioteca` llegue a `devops`.
