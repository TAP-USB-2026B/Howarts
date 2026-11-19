"""Vistas del dashboard. Son delgadas: validan acceso y delegan en los servicios."""

from django.contrib.auth.decorators import login_required
from django.http import Http404, HttpResponseForbidden, JsonResponse
from django.shortcuts import render

from Howarts_app.views import ROLE_DATA

from .filtros import construir_contexto
from .providers import resolver
from .roles import puede_ver
from .services.panel import construir_panel
from .services.reportes import generar_csv


def _querystring_filtros(ctx) -> str:
    """Filtros activos para reenviarlos a gráficas y reportes."""
    partes = [f'desde={ctx.desde.isoformat()}', f'hasta={ctx.hasta.isoformat()}']
    if ctx.casa and not ctx.casa_fija:
        partes.append(f'casa={ctx.casa}')
    return '&'.join(partes)


def _casa_para_tema(user):
    """Decoración de la casa en el menú lateral (igual que la vista original)."""
    perfil = getattr(user, 'student_profile', None)
    if perfil is None:
        return None
    return {'key': perfil.house, 'label': perfil.get_house_display(), 'image': f'images/{perfil.house}.png'}


@login_required(login_url='login')
def panel(request):
    ctx, form = construir_contexto(request)
    rol = ROLE_DATA[ctx.rol] | {'key': ctx.rol}
    return render(request, 'dashboard/panel.html', {
        'user_name': request.user.get_full_name() or request.user.username,
        'role': rol,
        'student_house': _casa_para_tema(request.user) if ctx.rol == 'estudiante' else None,
        'filtros': form,
        'ctx': ctx,
        'panel': construir_panel(ctx, _querystring_filtros(ctx)),
    })


def _resolver_permitido(request, tipo, proveedor, elemento):
    """Devuelve (contexto, proveedor, elemento) o una respuesta 404/403."""
    clave = f'{proveedor}.{elemento}'
    encontrado = resolver(clave, tipo)
    if encontrado is None:
        raise Http404('No existe.')
    ctx, _ = construir_contexto(request)
    if not puede_ver(ctx.rol, tipo, clave):
        return None, HttpResponseForbidden('No tienes permiso para ver este recurso.')
    return (ctx, *encontrado), None


@login_required(login_url='login')
def grafica_json(request, proveedor, grafica):
    datos, error = _resolver_permitido(request, 'graficas', proveedor, grafica)
    if error:
        return error
    ctx, prov, elemento = datos
    return JsonResponse(prov.grafica(elemento, ctx).como_json())


@login_required(login_url='login')
def reporte_csv(request, proveedor, reporte):
    datos, error = _resolver_permitido(request, 'reportes', proveedor, reporte)
    if error:
        return error
    ctx, prov, elemento = datos
    return generar_csv(prov.reporte(elemento, ctx), ctx)
