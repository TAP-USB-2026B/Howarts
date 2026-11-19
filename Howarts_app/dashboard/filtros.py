"""Filtros de periodo y casa (spec `filtros`) y construcción del contexto."""

from datetime import date

from django import forms
from django.utils import timezone

from . import casas
from .contexto import ContextoDashboard
from .roles import ROLES_CASA_FIJA, obtener_rol


class FiltroForm(forms.Form):
    desde = forms.DateField(
        required=False, label='Desde',
        widget=forms.DateInput(attrs={'type': 'date', 'class': 'form-control form-control-sm'}),
        error_messages={'invalid': 'Fecha "desde" inválida.'},
    )
    hasta = forms.DateField(
        required=False, label='Hasta',
        widget=forms.DateInput(attrs={'type': 'date', 'class': 'form-control form-control-sm'}),
        error_messages={'invalid': 'Fecha "hasta" inválida.'},
    )
    casa = forms.ChoiceField(
        required=False, label='Casa',
        choices=[('', 'Todas las casas'), *casas.CASAS],
        widget=forms.Select(attrs={'class': 'form-select form-select-sm'}),
        error_messages={'invalid_choice': 'La casa seleccionada no existe.'},
    )

    def clean(self):
        datos = super().clean()
        desde, hasta = datos.get('desde'), datos.get('hasta')
        if desde and hasta and desde > hasta:
            raise forms.ValidationError('La fecha "desde" no puede ser mayor que "hasta".')
        return datos


def periodo_por_defecto(hoy: date | None = None) -> tuple[date, date]:
    hoy = hoy or timezone.localdate()
    return date(hoy.year, 1, 1), date(hoy.year, 12, 31)


def casa_del_usuario(user) -> str | None:
    """Casa propia del usuario.

    Hoy solo existe en StudentProfile (estudiantes y prefectos con perfil).
    DEP-DASH-02: cuando el Módulo 2 guarde la casa del Jefe de Casa, agregarla aquí.
    """
    perfil = getattr(user, 'student_profile', None)
    return perfil.house if perfil else None


def construir_contexto(request) -> tuple[ContextoDashboard, FiltroForm]:
    """Lee los filtros del GET y aplica el alcance del rol en el servidor."""
    form = FiltroForm(request.GET or None)
    desde, hasta = periodo_por_defecto()
    casa = None

    if form.is_bound:
        form.is_valid()
        datos = form.cleaned_data
        # Las fechas solo se usan si el periodo completo es válido.
        if not form.non_field_errors() and 'desde' not in form.errors and 'hasta' not in form.errors:
            desde = datos.get('desde') or desde
            hasta = datos.get('hasta') or hasta
            if desde > hasta:  # p. ej. solo "desde" en un año futuro
                desde, hasta = periodo_por_defecto()
        casa = datos.get('casa') or None

    rol = obtener_rol(request.user)
    casa_fija = rol in ROLES_CASA_FIJA
    if casa_fija:
        casa = casa_del_usuario(request.user)  # se ignora lo que venga en la URL

    contexto = ContextoDashboard(
        usuario=request.user, rol=rol, casa=casa,
        desde=desde, hasta=hasta, casa_fija=casa_fija,
    )
    return contexto, form
