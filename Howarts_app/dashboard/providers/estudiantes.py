"""Proveedor de estudiantes — disponible desde ya.

Origen: `Howarts_app.StudentProfile` (usuario + casa). Cuando el Módulo 2
(Estudiantes y profesores) amplíe el perfil (año, estado…), los indicadores
nuevos se agregan aquí.
"""

from django.db.models import Count

from .. import casas
from .base import Proveedor


class ProveedorEstudiantes(Proveedor):
    clave = 'estudiantes'
    app_label = 'Howarts_app'

    INDICADORES = {
        'total': ('Estudiantes activos', 'bi-mortarboard'),
        'por_casa': ('Estudiantes por casa', 'bi-shield-shaded'),
        'de_mi_casa': ('Estudiantes de mi casa', 'bi-people'),
        'mi_casa': ('Mi casa', 'bi-shield-check'),
    }
    GRAFICAS = {
        'por_casa': ('Estudiantes por casa', 'doughnut'),
    }
    REPORTES = {
        'por_casa': ('Estudiantes por casa', ['Casa', 'Estudiantes activos']),
    }

    # ------------------------------------------------------------ consultas
    def _activos(self, ctx):
        qs = self.modelo('StudentProfile').objects.filter(user__is_active=True)
        if ctx.casa:
            qs = qs.filter(house=ctx.casa)
        return qs

    def _conteo_por_casa(self, ctx) -> list[tuple[str, int]]:
        """[(clave_casa, total), …] en el orden oficial, incluyendo casas en 0."""
        filas = self._activos(ctx).values('house').annotate(total=Count('id'))
        totales = {f['house']: f['total'] for f in filas}
        claves = [ctx.casa] if ctx.casa else [c for c, _ in casas.CASAS]
        return [(c, totales.get(c, 0)) for c in claves]

    # ------------------------------------------------------------ indicadores
    def indicador_total(self, ctx):
        return self._activos(ctx).count()

    def indicador_por_casa(self, ctx):
        conteo = self._conteo_por_casa(ctx)
        return {
            'valor': sum(n for _, n in conteo),
            'detalle': tuple((casas.NOMBRES[c], n) for c, n in conteo),
        }

    def indicador_de_mi_casa(self, ctx):
        if not ctx.casa:
            return None  # DEP-DASH-02: casa del Jefe de Casa aún no disponible
        return {'valor': self._activos(ctx).count(), 'resaltado': casas.NOMBRES[ctx.casa]}

    def indicador_mi_casa(self, ctx):
        if not ctx.casa:
            return None
        return {'valor': casas.NOMBRES[ctx.casa], 'resaltado': casas.NOMBRES[ctx.casa]}

    # ------------------------------------------------------------ gráficas
    def grafica_por_casa(self, ctx):
        conteo = self._conteo_por_casa(ctx)
        if not any(n for _, n in conteo):
            return None
        return (
            [casas.NOMBRES[c] for c, _ in conteo],
            [{'label': 'Estudiantes', 'data': [n for _, n in conteo],
              'backgroundColor': casas.colores(c for c, _ in conteo)}],
        )

    # ------------------------------------------------------------ reportes
    def reporte_por_casa(self, ctx):
        return [(casas.NOMBRES[c], n) for c, n in self._conteo_por_casa(ctx)]
