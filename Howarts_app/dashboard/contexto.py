"""Contexto común que reciben todos los proveedores (design.md D4)."""

from dataclasses import dataclass
from datetime import date


@dataclass(frozen=True)
class ContextoDashboard:
    usuario: object       # instancia de User
    rol: str
    casa: str | None      # None = todas las casas
    desde: date
    hasta: date
    casa_fija: bool       # True para estudiante, prefecto y jefe_casa

    @property
    def es_personal(self) -> bool:
        """El estudiante solo ve sus propios registros (préstamos, multas…)."""
        return self.rol == 'estudiante'
