"""Generación de reportes CSV compatibles con Excel en español (design.md D7)."""

import csv

from django.http import HttpResponse

BOM = '﻿'
SEPARADOR = ';'


def generar_csv(reporte, ctx) -> HttpResponse:
    nombre = f'{reporte.clave}_{ctx.desde.isoformat()}_{ctx.hasta.isoformat()}.csv'
    respuesta = HttpResponse(content_type='text/csv; charset=utf-8')
    respuesta['Content-Disposition'] = f'attachment; filename="{nombre}"'
    respuesta.write(BOM)

    escritor = csv.writer(respuesta, delimiter=SEPARADOR)
    escritor.writerow(reporte.encabezados)
    if reporte.sin_datos:
        escritor.writerow(['Sin datos'])
    else:
        escritor.writerows(reporte.filas)
    return respuesta
