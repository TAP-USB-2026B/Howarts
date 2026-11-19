"""Casas de Hogwarts y sus colores oficiales (especificacion.md, sección Colores)."""

from Howarts_app.models import StudentProfile

COLORES = {
    'gryffindor': '#740001',
    'hufflepuff': '#FFDB00',
    'ravenclaw': '#0E1A40',
    'slytherin': '#1A472A',
}

# Lista ordenada de (clave, nombre) tomada del modelo existente.
CASAS = tuple(StudentProfile.HOUSES)
NOMBRES = dict(CASAS)


def colores(claves) -> list[str]:
    return [COLORES[c] for c in claves]
