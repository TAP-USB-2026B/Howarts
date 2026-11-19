"""Arma el contenido del panel según el rol (spec `panel-por-rol`)."""

from django.urls import reverse

from ..providers import resolver
from ..roles import widgets_de


def construir_panel(ctx, querystring: str = '') -> dict:
    widgets = widgets_de(ctx.rol)
    sufijo = f'?{querystring}' if querystring else ''

    indicadores = []
    for clave in widgets['indicadores']:
        encontrado = resolver(clave, 'indicadores')
        if encontrado:
            proveedor, elemento = encontrado
            indicadores.append(proveedor.indicador(elemento, ctx))

    graficas = []
    for clave in widgets['graficas']:
        encontrado = resolver(clave, 'graficas')
        if encontrado:
            proveedor, elemento = encontrado
            titulo, tipo = proveedor.GRAFICAS[elemento]
            url = reverse('dashboard_grafica', args=[proveedor.clave, elemento]) + sufijo
            graficas.append({'clave': clave, 'titulo': titulo, 'tipo': tipo, 'url': url})

    reportes = []
    for clave in widgets['reportes']:
        encontrado = resolver(clave, 'reportes')
        if encontrado:
            proveedor, elemento = encontrado
            titulo, _ = proveedor.REPORTES[elemento]
            url = reverse('dashboard_reporte', args=[proveedor.clave, elemento]) + sufijo
            reportes.append({'clave': clave, 'titulo': titulo, 'url': url})

    return {'indicadores': indicadores, 'graficas': graficas, 'reportes': reportes}
