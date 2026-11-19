## 1. Estructura de la app

- [ ] 1.1 Crear la app `quidditch` con carpetas `models/`, `controllers/`, `services/`, `templates/quidditch/`, `tests/` y `urls.py`
- [ ] 1.2 Registrar `quidditch` en `INSTALLED_APPS` e incluir sus URLs bajo `/quidditch/` en `urls.py`
- [ ] 1.3 Crear el modelo abstracto `RegistroDeportivo` (creado_por, creado_en, actualizado_en)

## 2. Modelos y migraciones

- [ ] 2.1 Crear `EquipoQuidditch` (casa, temporada) con `UniqueConstraint(casa, temporada)`
- [ ] 2.2 Crear `Jugador` (posicion con `TextChoices`, is_captain, activo) con `UniqueConstraint` de Capitán activo único y FK a `StudentProfile` y `EquipoQuidditch`
- [ ] 2.3 Crear `Entrenamiento` (fecha, hora, lugar, notas, cancelado) con FK a `EquipoQuidditch`
- [ ] 2.4 Crear `AsistenciaEntrenamiento` (confirmada, asistio) con FK a `Jugador` y `Entrenamiento`
- [ ] 2.5 Crear `Partido` (temporada, fecha, hora, lugar, arbitro, estado con `TextChoices`) con FK a `EquipoQuidditch` (local y visitante)
- [ ] 2.6 Crear `ResultadoPartido` (goles_local, goles_visitante, snitch_capturada, equipo_snitch) con `OneToOneField` a `Partido` y puntos calculados automáticamente
- [ ] 2.7 Crear `GolPartido` (equipo, notas) con FK a `Partido` y `Jugador`
- [ ] 2.8 Exportar los modelos en `models/__init__.py` y generar la migración inicial

## 3. Permisos y control de acceso

- [ ] 3.1 Implementar `services/permisos.py` con `es_capitan_de(usuario, equipo)`, `puede_gestionar_partido(usuario, partido)` y `puede_ver_equipo(usuario)`
- [ ] 3.2 Implementar validación de inscripción por casa en `services/equipo.py`
- [ ] 3.3 Proteger todas las vistas con `@login_required` y devolver 403 con `PermissionDenied` según el servicio

## 4. Equipos y plantilla

- [ ] 4.1 Vista de detalle del equipo (plantilla, posiciones, Capitán) para el Capitán y el Jefe de Casa
- [ ] 4.2 Formulario de inscripción de jugador con validación de casa y cupo de posición
- [ ] 4.3 Vista de baja de jugador con conservación del historial
- [ ] 4.4 Servicio `proponer_capitan` y vista de confirmación del Jefe de Casa

## 5. Entrenamientos

- [ ] 5.1 Formulario de programación de entrenamiento (fecha futura obligatoria) para el Capitán
- [ ] 5.2 Vista de confirmación/declinación de asistencia para los jugadores
- [ ] 5.3 Registro de asistencia real por el Capitán tras el entrenamiento
- [ ] 5.4 Listado de entrenamientos del equipo con estado de asistencia

## 6. Partidos y resultados

- [ ] 6.1 Formulario de programación de partido para el Jefe de Casa y el Director, con validación de conflicto de fechas
- [ ] 6.2 Vistas de cambio de estado del partido (en_juego, finalizado, cancelado)
- [ ] 6.3 Formulario de registro de resultado: goles, Snitch, anotador de cada gol; puntos calculados automáticamente
- [ ] 6.4 Resultado inmutable: sin borrado; correcciones como anotaciones
- [ ] 6.5 Calendario de partidos consultable por todos los usuarios autenticados, con filtros por equipo, fecha y estado

## 7. Estadísticas

- [ ] 7.1 Función `services/estadisticas.py::estadisticas_jugador(jugador, temporada)` con goles, Snitch y partidos
- [ ] 7.2 Vista de perfil deportivo del jugador con sus estadísticas por temporada
- [ ] 7.3 Listado de estadísticas del equipo para el Capitán y el Jefe de Casa

## 8. Copa de Quidditch

- [ ] 8.1 Función `services/copa.py::tabla_posiciones(temporada)` calculada con ORM (victorias, derrotas, puntos a favor, en contra, diferencia)
- [ ] 8.2 Vista de tabla de posiciones consultable por todos los usuarios autenticados
- [ ] 8.3 Actualización automática de la tabla al registrar un resultado

## 9. Interfaz e integración

- [ ] 9.1 Plantillas que extienden `base.html` (AdminLTE 4), en español, con etiquetas accesibles y responsive
- [ ] 9.2 Actualizar los enlaces "Quidditch" del menú en `ROLE_DATA` para director, jefe_casa y estudiante
- [ ] 9.3 Crear el hook `services/notificaciones.py::notificar` (sin envío real) para el módulo 10

## 10. Pruebas

- [ ] 10.1 Pruebas de inscripción: estudiante de otra casa rechazado; cupo de posición respetado
- [ ] 10.2 Pruebas de permisos: Capitán solo gestiona su equipo; Jefe de Casa no gestiona equipos ajenos; estudiante no puede programar partidos
- [ ] 10.3 Pruebas de cálculo de puntos: gol = 10 pts, Snitch = 150 pts; resultado inmutable
- [ ] 10.4 Pruebas de tabla de posiciones: orden correcto por victorias y diferencia de puntos
- [ ] 10.5 Pruebas de cambio de Capitán: requiere confirmación del Jefe de Casa; Capitán único activo por equipo
- [ ] 10.6 Pruebas de acceso anónimo: redirect a login en todas las páginas

## 11. Datos de ejemplo y documentación

- [ ] 11.1 Comando `seed_quidditch` con datos ficticios (cuatro equipos, jugadores, un partido con resultado)
- [ ] 11.2 README del módulo con rutas, roles y el hook de notificaciones
- [ ] 11.3 Ejecutar `openspec validate agregar-modulo-quidditch --strict` y abrir el PR a `devops`

## 12. Abiertas — dependen de Estudiantes y permisos (módulo 2)

> Se cierran cuando el módulo 2 (`feature/estudiantes-profesores`) esté integrado en `devops` con el contrato indicado en `design.md` → Dependencias abiertas.

- [ ] 12.1 [DEP-QUI-01] Implementar `casa_de_jefe(usuario)` en `services/permisos.py` con el contrato del módulo 2 (casa asignada al jefe de casa)
- [ ] 12.2 [DEP-QUI-01] Validar en `puede_gestionar_partido` que el Jefe de Casa pertenece a uno de los equipos del partido
- [ ] 12.3 [DEP-QUI-01] Pruebas de que el Jefe de Casa solo programa partidos de su equipo y recibe 403 para los demás
