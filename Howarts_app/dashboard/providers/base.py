"""Clase base de los proveedores de indicadores (design.md D2).

Cómo funciona un proveedor:

* Declara en INDICADORES, GRAFICAS y REPORTES lo que sabe calcular, con su
  título. Eso permite pintar la tarjeta aunque el módulo no esté integrado.
* Para cada clave implementa un método `indicador_<clave>`, `grafica_<clave>`
  o `reporte_<clave>` que recibe el ContextoDashboard.
* Si la app de origen no está instalada, o el método no existe todavía, o el
  método devuelve None, el resultado es "Sin datos". Nunca se inventan cifras.

Para completar el proveedor de un módulo cuando se integre a devops basta con
agregar sus métodos; el resto del dashboard no cambia.
"""

from django.apps import apps

from ..tipos import Grafica, Indicador, Reporte


class Proveedor:
    clave: str = ''
    app_label: str = ''
    INDICADORES: dict = {}   # clave -> (titulo, icono)
    GRAFICAS: dict = {}      # clave -> (titulo, tipo_chartjs)
    REPORTES: dict = {}      # clave -> (titulo, encabezados)

    # ------------------------------------------------------------ utilidades
    def disponible(self) -> bool:
        return bool(self.app_label) and apps.is_installed(self.app_label)

    def modelo(self, nombre: str):
        """Obtiene un modelo del módulo de origen sin importarlo al cargar."""
        return apps.get_model(self.app_label, nombre)

    def _calcular(self, prefijo: str, clave: str, ctx):
        if not self.disponible():
            return None
        metodo = getattr(self, f'{prefijo}_{clave}', None)
        if metodo is None:
            return None
        return metodo(ctx)

    # ------------------------------------------------------------ indicadores
    def indicador(self, clave: str, ctx) -> Indicador:
        titulo, icono = self.INDICADORES[clave]
        resultado = self._calcular('indicador', clave, ctx)
        base = {'clave': f'{self.clave}.{clave}', 'titulo': titulo, 'icono': icono}
        if resultado is None:
            return Indicador(**base)
        if isinstance(resultado, dict):
            return Indicador(**base, **resultado)
        return Indicador(**base, valor=resultado)

    # ------------------------------------------------------------ gráficas
    def grafica(self, clave: str, ctx) -> Grafica:
        titulo, tipo = self.GRAFICAS[clave]
        resultado = self._calcular('grafica', clave, ctx)
        base = {'clave': f'{self.clave}.{clave}', 'titulo': titulo, 'tipo': tipo}
        if resultado is None:
            return Grafica(**base)
        labels, datasets = resultado
        return Grafica(**base, labels=tuple(labels), datasets=tuple(datasets))

    # ------------------------------------------------------------ reportes
    def reporte(self, clave: str, ctx) -> Reporte:
        titulo, encabezados = self.REPORTES[clave]
        filas = self._calcular('reporte', clave, ctx)
        if filas is None:
            return Reporte(clave=clave, titulo=titulo, encabezados=tuple(encabezados), sin_datos=True)
        return Reporte(clave=clave, titulo=titulo, encabezados=tuple(encabezados),
                       filas=tuple(tuple(f) for f in filas))
