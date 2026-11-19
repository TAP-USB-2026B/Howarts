# Módulo 7 — Épicas e historias de usuario: Quidditch

## EP-QUI-01 — Gestión de equipos y plantilla

Como Capitán de un equipo de Quidditch, quiero gestionar la plantilla de mi equipo para tener siempre la alineación correcta antes de cada partido.

### HU-QUI-01.1 — Inscribir un jugador

**Como** Capitán,
**quiero** inscribir a un estudiante de mi casa en el equipo,
**para que** pueda participar en entrenamientos y partidos.

**Criterios de aceptación:**
- Solo puedo inscribir estudiantes que pertenezcan a la misma casa del equipo.
- El sistema me impide inscribir a un estudiante si el cupo de su posición está lleno.
- Si el estudiante ya está inscrito, el sistema me muestra un aviso y no crea un duplicado.

### HU-QUI-01.2 — Asignar posición

**Como** Capitán,
**quiero** asignar o cambiar la posición de un jugador (Buscador, Guardián, Golpeador, Cazador),
**para** definir la alineación del equipo.

**Criterios de aceptación:**
- El sistema valida que no haya más de 1 Buscador, 1 Guardián, 2 Golpeadores ni 3 Cazadores activos.
- Si cambio la posición a una que ya está al máximo, el sistema me pide confirmar o reorganizar.

### HU-QUI-01.3 — Dar de baja a un jugador

**Como** Capitán,
**quiero** dar de baja a un jugador del equipo,
**para** reflejar que ya no participa.

**Criterios de aceptación:**
- El jugador dado de baja no aparece en las alineaciones ni en las convocatorias futuras.
- Su historial de partidos y estadísticas anteriores se conserva.

### HU-QUI-01.4 — Cambio de Capitán

**Como** Capitán,
**quiero** proponer a otro jugador de la plantilla como nuevo Capitán,
**para** traspasar la responsabilidad de gestión del equipo.

**Criterios de aceptación:**
- El cambio requiere la confirmación del Jefe de Casa.
- Mientras no se confirme, el Capitán actual sigue con sus funciones.
- Una vez confirmado, el nuevo Capitán tiene acceso completo a la gestión del equipo.

---

## EP-QUI-02 — Gestión de entrenamientos

Como Capitán, quiero planificar los entrenamientos del equipo para preparar a mis jugadores de cara a los partidos.

### HU-QUI-02.1 — Programar entrenamiento

**Como** Capitán,
**quiero** programar una sesión de entrenamiento con fecha, hora y lugar,
**para que** los jugadores sepan cuándo y dónde presentarse.

**Criterios de aceptación:**
- El entrenamiento debe tener fecha futura.
- El sistema muestra el entrenamiento en el calendario del equipo.
- Los jugadores inscritos reciben la convocatoria (punto de integración con módulo 10).

### HU-QUI-02.2 — Confirmar asistencia

**Como** jugador,
**quiero** confirmar o declinar mi asistencia a un entrenamiento,
**para que** el Capitán sepa con quién cuenta.

**Criterios de aceptación:**
- Puedo cambiar mi respuesta hasta la hora del entrenamiento.
- El Capitán ve el resumen de confirmaciones antes del entrenamiento.

### HU-QUI-02.3 — Registrar asistencia real

**Como** Capitán,
**quiero** registrar quiénes asistieron realmente a la sesión de entrenamiento,
**para** hacer seguimiento de la participación de cada jugador.

**Criterios de aceptación:**
- Puedo marcar la asistencia jugador por jugador.
- El registro queda bloqueado para edición 24 horas después del entrenamiento.

---

## EP-QUI-03 — Gestión de partidos y resultados

Como Jefe de Casa o Director, quiero gestionar el calendario de partidos de Quidditch para organizar la temporada.

### HU-QUI-03.1 — Programar partido

**Como** Jefe de Casa o Director,
**quiero** programar un partido entre dos equipos con fecha, hora, lugar y árbitro,
**para** armar el calendario de la Copa de Quidditch.

**Criterios de aceptación:**
- No puedo programar dos partidos de un mismo equipo en la misma fecha.
- El partido queda visible en el calendario para todos los usuarios autenticados.

### HU-QUI-03.2 — Registrar resultado

**Como** Jefe de Casa o Director,
**quiero** registrar el resultado de un partido (goles por equipo, captura de la Snitch),
**para** actualizar la tabla de posiciones automáticamente.

**Criterios de aceptación:**
- El sistema calcula los puntos: gol = 10 pts, captura de Snitch = 150 pts.
- Una vez registrado, el resultado no se puede borrar; se corrige con una anotación.
- La tabla de posiciones se actualiza al guardar el resultado.

### HU-QUI-03.3 — Consultar calendario

**Como** cualquier usuario autenticado,
**quiero** ver el calendario de partidos y los resultados pasados,
**para** seguir la temporada de Quidditch.

**Criterios de aceptación:**
- Puedo filtrar por equipo, fecha o estado del partido.
- Los resultados muestran puntos y quién capturó la Snitch.

---

## EP-QUI-04 — Estadísticas y Copa de Quidditch

Como estudiante o Director, quiero ver las estadísticas y la tabla de posiciones para conocer el estado actual de la temporada.

### HU-QUI-04.1 — Estadísticas de jugador

**Como** cualquier usuario autenticado,
**quiero** ver las estadísticas de un jugador (goles, Snitch, partidos),
**para** conocer el rendimiento individual.

**Criterios de aceptación:**
- Las estadísticas se calculan desde los resultados registrados, no de datos fijos.
- Se muestran por temporada activa.

### HU-QUI-04.2 — Tabla de posiciones Copa de Quidditch

**Como** cualquier usuario autenticado,
**quiero** ver la tabla de posiciones de la Copa de Quidditch,
**para** saber qué casa va ganando el torneo.

**Criterios de aceptación:**
- La tabla muestra victorias, derrotas, puntos a favor y en contra, y una diferencia de puntos.
- Se ordena por victorias y, en caso de empate, por diferencia de puntos.
- Se actualiza en tiempo real al registrarse un nuevo resultado.
