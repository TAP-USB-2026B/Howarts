# Controllers

Aquí se organizan las vistas y los casos de uso que atienden las peticiones HTTP.

Ejemplos sugeridos:

- `student_controller.py`: listado y detalle de estudiantes.
- `house_controller.py`: casas y puntos.
- `library_controller.py`: catálogo y préstamos.
- `quidditch_controller.py`: equipos y partidos.

Reglas recomendadas:

- Validar permisos antes de modificar información.
- Mantener las funciones pequeñas y enfocadas en un caso de uso.
- Mover la lógica compleja a servicios, no a la plantilla.
- Proteger las vistas privadas con `@login_required`.

