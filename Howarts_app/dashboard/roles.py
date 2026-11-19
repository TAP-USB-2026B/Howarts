"""Rol del usuario y qué ve cada rol en su panel (design.md D3).

Las claves tienen la forma "proveedor.elemento". Para agregar o quitar algo
del panel de un rol basta con editar WIDGETS_POR_ROL.
"""

from Howarts_app.views import ROLE_DATA

ROL_POR_DEFECTO = 'estudiante'

WIDGETS_POR_ROL = {
    'director': {
        'indicadores': [
            'estudiantes.total', 'estudiantes.por_casa', 'puntos.clasificacion',
            'biblioteca.prestamos_activos', 'biblioteca.prestamos_vencidos',
            'eventos.del_periodo', 'eventos.mensajes_sin_leer', 'enfermeria.atenciones',
        ],
        'graficas': ['puntos.por_casa', 'estudiantes.por_casa', 'biblioteca.prestamos_por_mes'],
        'reportes': ['estudiantes.por_casa', 'puntos.copa', 'biblioteca.prestamos', 'biblioteca.restringida'],
    },
    'subdirector': {
        'indicadores': [
            'estudiantes.total', 'estudiantes.por_casa', 'puntos.clasificacion',
            'biblioteca.prestamos_activos', 'biblioteca.prestamos_vencidos',
            'eventos.del_periodo', 'eventos.mensajes_sin_leer',
        ],
        'graficas': ['puntos.por_casa', 'estudiantes.por_casa', 'biblioteca.prestamos_por_mes'],
        'reportes': ['estudiantes.por_casa', 'puntos.copa', 'biblioteca.prestamos', 'biblioteca.restringida'],
    },
    'profesor': {
        'indicadores': [
            'academico.mis_cursos', 'academico.asistencia_promedio', 'academico.promedio_calificaciones',
            'biblioteca.solicitudes_restringidas', 'puntos.clasificacion',
        ],
        'graficas': ['academico.calificaciones_por_curso'],
        'reportes': ['puntos.copa'],
    },
    'jefe_casa': {
        'indicadores': ['estudiantes.de_mi_casa', 'puntos.mi_casa', 'puntos.clasificacion'],
        'graficas': ['puntos.por_casa'],
        'reportes': ['estudiantes.por_casa', 'puntos.copa'],
    },
    'prefecto': {
        'indicadores': ['estudiantes.de_mi_casa', 'puntos.mi_casa', 'conserjeria.reportes_disciplinarios'],
        'graficas': ['puntos.por_casa'],
        'reportes': [],
    },
    'bibliotecario': {
        'indicadores': [
            'biblioteca.prestamos_activos', 'biblioteca.prestamos_vencidos',
            'biblioteca.reservas_activas', 'biblioteca.multas_pendientes',
        ],
        'graficas': ['biblioteca.prestamos_por_mes'],
        'reportes': ['biblioteca.prestamos', 'biblioteca.restringida'],
    },
    'conserje': {
        'indicadores': [
            'conserjeria.incidencias_abiertas', 'conserjeria.mantenimientos_pendientes', 'eventos.proximos',
        ],
        'graficas': ['conserjeria.incidencias_por_mes'],
        'reportes': [],
    },
    'enfermero': {
        'indicadores': ['enfermeria.atenciones', 'enfermeria.citas_pendientes'],
        'graficas': ['enfermeria.atenciones_por_mes'],
        'reportes': [],
    },
    'estudiante': {
        'indicadores': [
            'estudiantes.mi_casa', 'puntos.mi_casa', 'biblioteca.mis_prestamos',
            'biblioteca.mis_multas', 'eventos.proximos',
        ],
        'graficas': ['puntos.por_casa'],
        'reportes': [],
    },
}

# Roles que solo pueden ver su propia casa (filtros.md: "Casa fija").
ROLES_CASA_FIJA = {'estudiante', 'prefecto', 'jefe_casa'}


def obtener_rol(user) -> str:
    """Misma regla que la vista original: primer grupo que exista en ROLE_DATA."""
    for nombre in user.groups.values_list('name', flat=True):
        if nombre in ROLE_DATA:
            return nombre
    return ROL_POR_DEFECTO


def widgets_de(rol: str) -> dict:
    return WIDGETS_POR_ROL.get(rol, WIDGETS_POR_ROL[ROL_POR_DEFECTO])


def puede_ver(rol: str, tipo: str, clave: str) -> bool:
    """tipo: 'indicadores', 'graficas' o 'reportes'."""
    return clave in widgets_de(rol)[tipo]
