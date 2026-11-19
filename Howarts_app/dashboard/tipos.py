"""Estructuras de datos que viajan del backend a las plantillas y al JSON."""

from dataclasses import dataclass, field


@dataclass(frozen=True)
class Indicador:
    """Una tarjeta del panel.

    `valor` es None cuando no hay datos (módulo no integrado o sin
    información); la plantilla muestra entonces "Sin datos".
    `detalle` es una lista opcional de pares (etiqueta, valor), por ejemplo
    los estudiantes de cada casa o la clasificación de la Copa.
    """

    clave: str
    titulo: str
    icono: str = 'bi-stars'
    valor: object = None
    detalle: tuple = field(default_factory=tuple)
    resaltado: str | None = None

    @property
    def sin_datos(self) -> bool:
        return self.valor is None


@dataclass(frozen=True)
class Grafica:
    """Datos listos para Chart.js (ver design.md D6)."""

    clave: str
    titulo: str
    tipo: str
    labels: tuple = field(default_factory=tuple)
    datasets: tuple = field(default_factory=tuple)

    @property
    def sin_datos(self) -> bool:
        return not self.labels

    def como_json(self) -> dict:
        return {
            'tipo': self.tipo,
            'titulo': self.titulo,
            'labels': list(self.labels),
            'datasets': [dict(d) for d in self.datasets],
            'sin_datos': self.sin_datos,
        }


@dataclass(frozen=True)
class Reporte:
    """Contenido de un reporte CSV."""

    clave: str
    titulo: str
    encabezados: tuple
    filas: tuple = field(default_factory=tuple)
    sin_datos: bool = False
