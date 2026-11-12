"""Punto de partida para controladores del proyecto.

Los controladores reciben la petición, coordinan el caso de uso y devuelven
una respuesta. Mantener la lógica de negocio fuera de este módulo.
"""

from django.contrib.auth.decorators import login_required
from django.shortcuts import render


@login_required
def placeholder(request):
    """Vista temporal para validar que el paquete de controladores funciona."""
    return render(request, 'dashboard.html')

