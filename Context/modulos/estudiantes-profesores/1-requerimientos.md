# Módulo 2 — Requerimientos: Estudiantes y profesores

## Ficha

| Campo | Valor |
|---|---|
| App Django | `perfiles` |
| Responsable (P) | Im-Samuel |
| Colaborador (C) | kynalil |
| Fase | MVP (Fase 1) |
| Orden de integración | 1 |

---

## Requerimientos funcionales

### RF-ESP-01 — Ver perfil completo del estudiante
El sistema DEBE mostrar el perfil de un estudiante con: nombre, apellido, username, casa asignada, año académico (1–7), estado (activo/inactivo/graduado/expulsado), varita y mascota.

### RF-ESP-02 — Editar perfil del estudiante
El Director y el Subdirector DEBEN poder editar cualquier perfil de estudiante. El Jefe de Casa DEBE poder editar solo los perfiles de estudiantes de su propia casa.

### RF-ESP-03 — Listar estudiantes con filtros
El sistema DEBE permitir listar estudiantes con filtros por casa, año académico y estado.

### RF-ESP-04 — Ver perfil del profesor
El sistema DEBE mostrar el perfil de un profesor con: nombre, apellido, casa asociada (si aplica) y estado (activo/inactivo).

### RF-ESP-05 — Editar perfil del profesor
El Director y el Subdirector DEBEN poder editar perfiles de profesores. Un profesor DEBE poder editar solo su propio perfil.

### RF-ESP-06 — Listar profesores
El sistema DEBE permitir listar profesores con filtros por casa asociada y estado.

### RF-ESP-07 — Asignar Jefe de Casa a una casa
El Director DEBE poder asignar a un usuario del grupo `jefe_casa` como responsable de una casa específica. Solo puede haber un jefe activo por casa.

### RF-ESP-08 — Ver jefes de casa por casa
El sistema DEBE mostrar el jefe de casa activo para cada una de las cuatro casas.

### RF-ESP-09 — Buscar usuarios por nombre o username
El sistema DEBE permitir buscar estudiantes y profesores por nombre completo o username con resultados filtrados por rol.

### RF-ESP-10 — Historial de cambios de casa y estado
El sistema DEBE registrar automáticamente los cambios de casa y estado de un estudiante, con fecha y usuario responsable del cambio.

---

## Requerimientos no funcionales

### RNF-ESP-01 — Acceso solo con sesión iniciada
Todas las páginas del módulo requieren sesión activa; un anónimo es redirigido al login.

### RNF-ESP-02 — Aislamiento por casa del Jefe de Casa
El Jefe de Casa solo puede ver y editar estudiantes de su propia casa. La validación se hace en el servidor.

### RNF-ESP-03 — Migraciones reproducibles y aditivas
Las migraciones DEBEN ser aditivas sobre `0003_house_student_examples.py` existente; no se elimina ningún campo previo.

### RNF-ESP-04 — Validaciones en servidor
Las validaciones de unicidad, formato y permisos se realizan en el servidor; los formularios del lado cliente son solo ayuda visual.

### RNF-ESP-05 — Trazabilidad de ediciones
Toda edición de un perfil guarda al usuario editor, la fecha y los campos modificados en un registro de auditoría.

---

## Modelo de datos propuesto

### Extensión de `StudentProfile` (existente)

```python
# Campos a agregar mediante nueva migración:
year          = IntegerField(choices=[(1,'Año 1'),...,(7,'Año 7')], default=1)
status        = CharField(choices=[('activo','Activo'),('inactivo','Inactivo'),
                                   ('graduado','Graduado'),('expulsado','Expulsado')], default='activo')
wand          = CharField(max_length=200, blank=True)
pet           = CharField(max_length=100, blank=True)
```

### Nueva entidad: `TeacherProfile`

```
TeacherProfile
  user          OneToOneField(User, related_name='teacher_profile')
  house         CharField(choices=HOUSES, blank=True)  # casa asociada (opcional)
  status        CharField(choices=[('activo','Activo'),('inactivo','Inactivo')], default='activo')
  created_at    DateTimeField(auto_now_add=True)
```

### Nueva entidad: `JefeDeCasaAssignment`

```
JefeDeCasaAssignment
  user          ForeignKey(User)                        # debe pertenecer al grupo jefe_casa
  house         CharField(choices=HOUSES)
  active        BooleanField(default=True)
  assigned_at   DateTimeField(auto_now_add=True)
  assigned_by   ForeignKey(User, related_name='assignments_made')
  UniqueConstraint(house, active=True) → un jefe activo por casa
```

### Nueva entidad: `ProfileEditLog`

```
ProfileEditLog
  content_type  ForeignKey(ContentType)
  object_id     PositiveIntegerField
  changed_by    ForeignKey(User)
  changed_at    DateTimeField(auto_now_add=True)
  fields_changed JSONField
```

---

## Dependencias

| Módulo | Tipo | Razón |
|---|---|---|
| Módulo 3 — Académico | Abierta (DEP-ESP-01) | Cursos asignados a profesores |

---

## Preguntas abiertas

1. ¿El campo `varita` y `mascota` son texto libre o tienen catálogo de opciones?
2. ¿Un estudiante expulsado puede seguir iniciando sesión?
3. ¿El historial de cambios de estado es visible para el estudiante mismo?
4. ¿Se necesita foto de perfil en MVP?
