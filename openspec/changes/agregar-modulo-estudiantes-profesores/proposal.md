# Propuesta: agregar-modulo-estudiantes-profesores

## Por qué

El sistema tiene autenticación y grupos de roles (ROLE_DATA en `views.py`) y un `StudentProfile` básico con solo `user` y `house`, pero carece de:

- Perfiles completos de estudiante (año, estado, varita, mascota).
- Perfiles de profesor con casa asociada.
- Mecanismo formal para asignar un Jefe de Casa a su casa.
- Búsqueda y filtros de usuarios por rol/casa/año.

Sin este módulo, todos los demás módulos que necesiten "¿qué casa tiene este estudiante?" o "¿qué casa gestiona este jefe?" deben hacer suposiciones o acceder directamente a grupos de Django sin una capa de dominio.

## Qué cambia

- **Nuevo campo `year`, `status`, `wand`, `pet` en `StudentProfile`** mediante migración aditiva.
- **Nueva entidad `TeacherProfile`** con casa asociada y estado.
- **Nueva entidad `JefeDeCasaAssignment`** que vincula formalmente a un usuario del grupo `jefe_casa` con una casa; es la fuente de verdad para todos los módulos que necesiten "casa del jefe de casa".
- **Nueva entidad `ProfileEditLog`** para trazabilidad de cambios.
- **Nueva app `perfiles`** con vistas CRUD protegidas por rol, filtros y búsqueda.
- Sin cambios breaking en `StudentProfile` existente.

## Capacidades nuevas

- `perfil-estudiante` — ver y editar perfil completo del estudiante
- `perfil-profesor` — ver y editar perfil del profesor
- `jefe-de-casa` — asignación del jefe de casa a su casa
- `busqueda-filtros` — búsqueda y filtros por casa, año, rol
- `control-acceso` — RBAC por rol para el módulo

## Impacto

| Elemento | Cambio |
|---|---|
| App nueva | `perfiles` |
| Entidades nuevas | `TeacherProfile`, `JefeDeCasaAssignment`, `ProfileEditLog` |
| Entidades modificadas | `StudentProfile` (nuevos campos, migración aditiva) |
| BREAKING | Ninguno |
| Dependencias abiertas | DEP-ESP-01: cursos del profesor (Módulo 3) |
| Integración con | Módulos 3, 4, 5, 6, 7, 8, 9 (todos consumen `JefeDeCasaAssignment`) |
