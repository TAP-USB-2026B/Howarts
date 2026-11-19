"""Funciones de apoyo compartidas por los proveedores."""

from datetime import date

MESES = ('Ene', 'Feb', 'Mar', 'Abr', 'May', 'Jun', 'Jul', 'Ago', 'Sep', 'Oct', 'Nov', 'Dic')


def meses_entre(desde: date, hasta: date) -> list[date]:
    """Primer día de cada mes entre `desde` y `hasta`, ambos incluidos."""
    actual = date(desde.year, desde.month, 1)
    resultado = []
    while actual <= hasta:
        resultado.append(actual)
        actual = date(actual.year + actual.month // 12, actual.month % 12 + 1, 1)
    return resultado


def etiqueta_mes(dia: date) -> str:
    return f'{MESES[dia.month - 1]} {dia.year}'


def serie_mensual(conteos: dict, desde: date, hasta: date):
    """Convierte {date(mes): total} en (labels, valores) con los meses en 0 incluidos."""
    meses = meses_entre(desde, hasta)
    return [etiqueta_mes(m) for m in meses], [conteos.get(m, 0) for m in meses]


def a_fecha(valor) -> date:
    """TruncMonth puede devolver datetime; lo normaliza a date."""
    return valor.date() if hasattr(valor, 'date') else valor
