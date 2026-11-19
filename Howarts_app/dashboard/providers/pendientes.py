"""Proveedores de módulos que todavía no están integrados en devops.

Declaran sus tarjetas, gráficas y reportes para que el panel los muestre con
"Sin datos". Cuando cada módulo se integre:

1. Confirmar el `app_label` real de su app Django.
2. Agregar los métodos `indicador_<clave>`, `grafica_<clave>` y
   `reporte_<clave>` consultando sus modelos con `self.modelo('Nombre')`.
3. (Opcional) mover la clase a su propio archivo, como `biblioteca.py`.

Ningún método aquí devuelve cifras: no hay datos ficticios (RNF-DASH-06).
"""

from .base import Proveedor


class ProveedorPuntos(Proveedor):
    """Módulo 5 — Puntos y Copa de las Casas (DEP-DASH-01).

    Al integrarse: `indicador_clasificacion` debe devolver
    {'valor': puntos_del_lider, 'detalle': ((nombre_casa, puntos), …)} ordenado
    de mayor a menor, y `grafica_por_casa` las cuatro casas con sus colores
    (ver `dashboard.casas`).
    """

    clave = 'puntos'
    app_label = 'puntos'
    INDICADORES = {
        'clasificacion': ('Copa de las Casas', 'bi-trophy'),
        'mi_casa': ('Puntos de mi casa', 'bi-gem'),
    }
    GRAFICAS = {'por_casa': ('Puntos por casa', 'bar')}
    REPORTES = {'copa': ('Copa de las Casas', ['Posición', 'Casa', 'Puntos'])}


class ProveedorAcademico(Proveedor):
    """Módulo 3 — Gestión académica (DEP-DASH-03)."""

    clave = 'academico'
    app_label = 'academico'
    INDICADORES = {
        'mis_cursos': ('Mis cursos', 'bi-journal-bookmark'),
        'asistencia_promedio': ('Asistencia promedio', 'bi-calendar-check'),
        'promedio_calificaciones': ('Promedio de calificaciones', 'bi-award'),
    }
    GRAFICAS = {'calificaciones_por_curso': ('Calificaciones promedio por curso', 'bar')}


class ProveedorEventos(Proveedor):
    """Módulo 10 — Eventos, ceremonias y comunicaciones (DEP-DASH-06 y 07)."""

    clave = 'eventos'
    app_label = 'eventos'
    INDICADORES = {
        'del_periodo': ('Eventos del periodo', 'bi-calendar3'),
        'proximos': ('Próximos eventos', 'bi-calendar-event'),
        'mensajes_sin_leer': ('Mensajes sin leer', 'bi-envelope'),
    }


class ProveedorConserjeria(Proveedor):
    """Módulo 9 — Conserjería, instalaciones y disciplina."""

    clave = 'conserjeria'
    app_label = 'conserjeria'
    INDICADORES = {
        'incidencias_abiertas': ('Incidencias abiertas', 'bi-exclamation-triangle'),
        'mantenimientos_pendientes': ('Mantenimientos pendientes', 'bi-tools'),
        'reportes_disciplinarios': ('Reportes disciplinarios del periodo', 'bi-clipboard-x'),
    }
    GRAFICAS = {'incidencias_por_mes': ('Incidencias por mes', 'line')}


class ProveedorEnfermeria(Proveedor):
    """Módulo 8 — Enfermería.

    RNF-DASH-03: solo totales agregados; nunca nombres ni diagnósticos.
    """

    clave = 'enfermeria'
    app_label = 'enfermeria'
    INDICADORES = {
        'atenciones': ('Atenciones del periodo', 'bi-heart-pulse'),
        'citas_pendientes': ('Citas pendientes', 'bi-clipboard2-pulse'),
    }
    GRAFICAS = {'atenciones_por_mes': ('Atenciones por mes', 'line')}


class ProveedorQuidditch(Proveedor):
    """Módulo 7 — Quidditch (DEP-DASH-05). Aún no aparece en ningún panel del MVP."""

    clave = 'quidditch'
    app_label = 'quidditch'
    INDICADORES = {
        'partidos_del_periodo': ('Partidos del periodo', 'bi-trophy-fill'),
    }
