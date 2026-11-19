# Módulo 2 — Épicas e historias de usuario: Estudiantes y profesores

## EP-ESP-01 — Gestión de perfiles de estudiante

**Descripción:** Todo el ciclo de vida del perfil de un estudiante en Hogwarts: consulta, creación implícita al asignar casa, edición y cambio de estado.

**Criterios de aceptación de la épica:**
- El perfil muestra todos los campos definidos en RF-ESP-01.
- Los permisos de edición respetan RF-ESP-02 y RNF-ESP-02.
- El historial de cambios queda registrado (RF-ESP-10).

### HU-ESP-01.1 — Ver mi propio perfil (estudiante)
> Como **estudiante** quiero ver mi perfil completo (casa, año, estado, varita, mascota) para conocer y verificar mis datos en el sistema.

**Criterios de aceptación:**
- Accedo a `/perfiles/me/` y veo todos mis datos.
- Si no tengo `StudentProfile`, veo un mensaje indicando que el perfil aún no está completo.

### HU-ESP-01.2 — Editar perfil de estudiante (director/subdirector)
> Como **Director o Subdirector** quiero editar el perfil de cualquier estudiante para corregir datos, cambiar año académico o actualizar su estado.

**Criterios de aceptación:**
- Puedo cambiar casa, año, estado, varita y mascota.
- El cambio queda registrado en `ProfileEditLog` con mi usuario y la fecha.
- No puedo dejar el año fuera del rango 1–7.

### HU-ESP-01.3 — Editar perfil de estudiante de mi casa (jefe de casa)
> Como **Jefe de Casa** quiero editar los perfiles de los estudiantes de mi casa para mantener sus datos actualizados.

**Criterios de aceptación:**
- Solo veo y edito estudiantes cuya `house` coincide con la mía en `JefeDeCasaAssignment`.
- Si intento acceder al perfil de un estudiante de otra casa, recibo 403.

---

## EP-ESP-02 — Gestión de perfiles de profesor

**Descripción:** Creación, consulta y edición del perfil de los profesores de Hogwarts.

### HU-ESP-02.1 — Ver mi propio perfil (profesor)
> Como **profesor** quiero ver mi perfil (casa asociada, estado) para verificar mis datos.

**Criterios de aceptación:**
- Accedo a `/perfiles/me/` y veo mi `TeacherProfile`.
- Puedo editar mi propio nombre de casa asociada.

### HU-ESP-02.2 — Listar y editar profesores (director/subdirector)
> Como **Director o Subdirector** quiero listar todos los profesores y editar sus perfiles para mantener el directorio académico.

**Criterios de aceptación:**
- Puedo filtrar por casa asociada y estado.
- Puedo activar o desactivar un profesor.

---

## EP-ESP-03 — Jefe de casa y relación con la casa

**Descripción:** Asignación del jefe de casa a cada una de las cuatro casas y visibilidad de esa asignación.

### HU-ESP-03.1 — Asignar jefe de casa (director)
> Como **Director** quiero asignar a un usuario del grupo `jefe_casa` como responsable de una casa específica para que pueda gestionar a sus estudiantes.

**Criterios de aceptación:**
- Solo el Director puede hacer esta asignación.
- Si la casa ya tiene un jefe activo, el sistema desactiva el anterior y activa el nuevo.
- La operación queda registrada con fecha y usuario responsable.

### HU-ESP-03.2 — Ver mi casa asignada (jefe de casa)
> Como **Jefe de Casa** quiero ver qué casa tengo asignada y la lista de mis estudiantes para gestionar mi equipo.

**Criterios de aceptación:**
- Accedo a `/perfiles/mi-casa/` y veo mi casa y la lista de estudiantes.
- Si no tengo casa asignada, veo un mensaje de aviso.

---

## EP-ESP-04 — Búsqueda y filtros

**Descripción:** Búsqueda de usuarios (estudiantes y profesores) con filtros combinables.

### HU-ESP-04.1 — Buscar usuarios por nombre o username
> Como **usuario autenticado con rol de gestión** quiero buscar a un estudiante o profesor por nombre o username para acceder rápidamente a su perfil.

**Criterios de aceptación:**
- El buscador devuelve resultados al escribir al menos 2 caracteres.
- Los resultados muestran nombre, username, casa y rol.
- Un Jefe de Casa solo ve resultados de su casa.
