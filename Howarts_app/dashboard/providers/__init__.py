"""Registro de proveedores: clave → instancia.

Para agregar un proveedor nuevo, importarlo y añadirlo a REGISTRO.
"""

from .biblioteca import ProveedorBiblioteca
from .estudiantes import ProveedorEstudiantes
from .pendientes import (
    ProveedorAcademico,
    ProveedorConserjeria,
    ProveedorEnfermeria,
    ProveedorEventos,
    ProveedorPuntos,
    ProveedorQuidditch,
)

REGISTRO = {p.clave: p for p in (
    ProveedorEstudiantes(),
    ProveedorPuntos(),
    ProveedorBiblioteca(),
    ProveedorAcademico(),
    ProveedorQuidditch(),
    ProveedorEventos(),
    ProveedorConserjeria(),
    ProveedorEnfermeria(),
)}

TIPOS = {
    'indicadores': 'INDICADORES',
    'graficas': 'GRAFICAS',
    'reportes': 'REPORTES',
}


def resolver(clave_completa: str, tipo: str):
    """'biblioteca.prestamos' → (proveedor, 'prestamos') o None si no existe."""
    nombre_proveedor, _, elemento = clave_completa.partition('.')
    proveedor = REGISTRO.get(nombre_proveedor)
    if proveedor is None or elemento not in getattr(proveedor, TIPOS[tipo]):
        return None
    return proveedor, elemento
