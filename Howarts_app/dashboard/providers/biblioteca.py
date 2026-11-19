"""Proveedor de biblioteca — Módulo 6 (rama feature/biblioteca).

Implementado contra los modelos definidos en
`openspec/changes/agregar-modulo-biblioteca` (Material, Ejemplar, Prestamo,
Reserva, Multa, AutorizacionRestringida). Mientras la app `biblioteca` no esté
en INSTALLED_APPS, todo responde "Sin datos".

Si el equipo de biblioteca cambia nombres de modelos o campos, solo hay que
ajustar este archivo (DEP-DASH-04).
"""

from django.db.models import Count
from django.db.models.functions import TruncMonth
from django.utils import timezone

from .base import Proveedor
from .utilidades import a_fecha, serie_mensual


class ProveedorBiblioteca(Proveedor):
    clave = 'biblioteca'
    app_label = 'biblioteca'

    INDICADORES = {
        'prestamos_activos': ('Préstamos activos', 'bi-book'),
        'prestamos_vencidos': ('Préstamos vencidos', 'bi-hourglass-bottom'),
        'reservas_activas': ('Reservas activas', 'bi-bookmark'),
        'multas_pendientes': ('Multas pendientes', 'bi-cash-coin'),
        'mis_prestamos': ('Mis préstamos activos', 'bi-book'),
        'mis_multas': ('Mis multas pendientes', 'bi-cash-coin'),
        'solicitudes_restringidas': ('Solicitudes de sección restringida', 'bi-lock'),
    }
    GRAFICAS = {
        'prestamos_por_mes': ('Préstamos por mes', 'line'),
    }
    REPORTES = {
        'prestamos': ('Préstamos de biblioteca',
                      ['Ejemplar', 'Material', 'Usuario', 'Fecha préstamo', 'Vencimiento', 'Devolución', 'Estado']),
        'restringida': ('Préstamos de sección restringida',
                        ['Ejemplar', 'Material', 'Usuario', 'Fecha préstamo', 'Autorizado por', 'Devolución']),
    }

    # ------------------------------------------------------------ consultas
    def _filtrar_usuario(self, qs, ctx, campo='usuario'):
        """Aplica el alcance del contexto: estudiante → solo lo suyo; casa → solo esa casa."""
        if ctx.es_personal:
            qs = qs.filter(**{campo: ctx.usuario})
        if ctx.casa:
            qs = qs.filter(**{f'{campo}__student_profile__house': ctx.casa})
        return qs

    def _prestamos(self, ctx):
        return self._filtrar_usuario(self.modelo('Prestamo').objects.all(), ctx)

    def _activos(self, ctx):
        return self._prestamos(ctx).filter(fecha_devolucion__isnull=True)

    def _del_periodo(self, ctx):
        return self._prestamos(ctx).filter(
            fecha_prestamo__date__gte=ctx.desde, fecha_prestamo__date__lte=ctx.hasta,
        )

    def _multas_pendientes(self, ctx):
        qs = self.modelo('Multa').objects.filter(pagada=False)
        return self._filtrar_usuario(qs, ctx, campo='prestamo__usuario')

    # ------------------------------------------------------------ indicadores
    def indicador_prestamos_activos(self, ctx):
        return self._activos(ctx).count()

    def indicador_prestamos_vencidos(self, ctx):
        return self._activos(ctx).filter(fecha_vencimiento__lt=timezone.localdate()).count()

    def indicador_reservas_activas(self, ctx):
        qs = self.modelo('Reserva').objects.filter(activa=True)
        return self._filtrar_usuario(qs, ctx).count()

    def indicador_multas_pendientes(self, ctx):
        return self._multas_pendientes(ctx).count()

    def indicador_mis_prestamos(self, ctx):
        return self._activos(ctx).filter(usuario=ctx.usuario).count()

    def indicador_mis_multas(self, ctx):
        return self._multas_pendientes(ctx).filter(prestamo__usuario=ctx.usuario).count()

    def indicador_solicitudes_restringidas(self, ctx):
        return self.modelo('AutorizacionRestringida').objects.filter(estado='pendiente').count()

    # ------------------------------------------------------------ gráficas
    def grafica_prestamos_por_mes(self, ctx):
        filas = (self._del_periodo(ctx)
                 .annotate(mes=TruncMonth('fecha_prestamo'))
                 .values('mes').annotate(total=Count('id')))
        conteos = {a_fecha(f['mes']): f['total'] for f in filas}
        if not conteos:
            return None
        labels, valores = serie_mensual(conteos, ctx.desde, ctx.hasta)
        return labels, [{'label': 'Préstamos', 'data': valores,
                         'borderColor': '#946B2D', 'backgroundColor': 'rgba(148,107,45,.2)', 'fill': True}]

    # ------------------------------------------------------------ reportes
    def reporte_prestamos(self, ctx):
        hoy = timezone.localdate()
        qs = self._del_periodo(ctx).select_related('ejemplar__material', 'usuario').order_by('fecha_prestamo')
        filas = []
        for p in qs:
            if p.fecha_devolucion:
                estado = 'Devuelto'
            elif p.fecha_vencimiento < hoy:
                estado = 'Vencido'
            else:
                estado = 'Activo'
            filas.append((p.ejemplar.codigo, p.ejemplar.material.titulo, p.usuario.username,
                          timezone.localtime(p.fecha_prestamo).date().isoformat(),
                          p.fecha_vencimiento.isoformat(),
                          p.fecha_devolucion.isoformat() if p.fecha_devolucion else '', estado))
        return filas

    def reporte_restringida(self, ctx):
        qs = (self._del_periodo(ctx).filter(autorizacion__isnull=False)
              .select_related('ejemplar__material', 'usuario', 'autorizacion__autorizado_por')
              .order_by('fecha_prestamo'))
        return [
            (p.ejemplar.codigo, p.ejemplar.material.titulo, p.usuario.username,
             timezone.localtime(p.fecha_prestamo).date().isoformat(),
             p.autorizacion.autorizado_por.username if p.autorizacion.autorizado_por else '',
             p.fecha_devolucion.isoformat() if p.fecha_devolucion else '')
            for p in qs
        ]
