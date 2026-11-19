# Diseño: agregar-modulo-estudiantes-profesores

## D1 — Nueva app `perfiles`

Se crea la app `perfiles` (no `estudiantes` ni `usuarios`) para agrupar todos los modelos de perfil de persona: estudiante, profesor y jefe de casa. Esto evita colisiones con el modelo `User` de Django y agrupa cohesivamente los datos de identidad del dominio.

## D2 — Migración aditiva sobre `StudentProfile` existente

Los campos `year`, `status`, `wand` y `pet` se agregan mediante una nueva migración `0004_studentprofile_extend.py` que respeta los datos de `0003_house_student_examples.py`. Todos los nuevos campos tienen `default` o `blank=True` para que la migración sea no destructiva.

## D3 — `JefeDeCasaAssignment` como fuente de verdad de casa del jefe

No se usa el perfil de Django ni atributos del `User` para saber qué casa gestiona un jefe de casa. `JefeDeCasaAssignment` es la única fuente de verdad:

```python
class JefeDeCasaAssignment(models.Model):
    user       = ForeignKey(User, on_delete=CASCADE)
    house      = CharField(max_length=20, choices=StudentProfile.HOUSES)
    active     = BooleanField(default=True)
    assigned_at  = DateTimeField(auto_now_add=True)
    assigned_by  = ForeignKey(User, related_name='assignments_made', on_delete=SET_NULL, null=True)

    class Meta:
        constraints = [
            UniqueConstraint(fields=['house'], condition=Q(active=True),
                             name='unique_active_jefe_por_casa')
        ]
```

El servicio `services/permisos.py::casa_de_jefe(usuario)` es el único punto de entrada; no se accede a `JefeDeCasaAssignment` directamente desde las vistas.

## D4 — Servicio `services/permisos.py`

```python
def casa_de_jefe(usuario) -> str | None:
    """Devuelve la house del jefe activo, o None si no tiene asignación."""

def puede_editar_estudiante(editor, estudiante_user) -> bool:
    """director/subdirector → True; jefe_casa → solo su casa; otros → False."""

def puede_editar_profesor(editor) -> bool:
    """director/subdirector → True; el propio profesor → True; otros → False."""

def es_rol(usuario, *roles) -> bool:
    """Atajo para group membership check."""
```

## D5 — Búsqueda con ORM anotado

La búsqueda de usuarios combina `Q(first_name__icontains=…) | Q(last_name__icontains=…) | Q(username__icontains=…)` con un `select_related('student_profile', 'teacher_profile')`. El Jefe de Casa aplica un filtro adicional `.filter(student_profile__house=casa_de_jefe(request.user))`.

## D6 — `ProfileEditLog` con `ContentType`

Usa el framework de contenidos de Django para registrar ediciones a cualquier perfil (estudiante o profesor) en una sola tabla:

```python
class ProfileEditLog(models.Model):
    content_type  = ForeignKey(ContentType, on_delete=CASCADE)
    object_id     = PositiveIntegerField()
    profile       = GenericForeignKey('content_type', 'object_id')
    changed_by    = ForeignKey(User, on_delete=SET_NULL, null=True)
    changed_at    = DateTimeField(auto_now_add=True)
    fields_changed = JSONField()
```

## D7 — Sin foto de perfil en MVP

La foto de perfil queda fuera del alcance del MVP. Se reserva un campo `photo` como `ImageField(blank=True, null=True)` para Fase 2.

## D8 — Integración con módulos dependientes

Todos los módulos que necesiten "casa del jefe" (Módulos 5, 6, 7, 8, 9) importarán `perfiles.services.permisos.casa_de_jefe`. Esto aísla la dependencia en un solo punto y resuelve la dependencia abierta DEP-QUI-01 declarada en el módulo 7.

## Dependencias abiertas

| ID | Descripción | Módulo origen |
|---|---|---|
| DEP-ESP-01 | Cursos y materias asignadas a cada profesor | Módulo 3 — Académico |

## Riesgos

| Riesgo | Mitigación |
|---|---|
| Migración rompe datos de ejemplo de `0003_...` | Todos los campos nuevos tienen `default` |
| Dos módulos tocan `StudentProfile` al mismo tiempo | Este módulo es orden 1; los demás dependen de él |

## Plan de migración

1. Crear app `perfiles` y registrarla en `INSTALLED_APPS`.
2. Correr `makemigrations perfiles` → `0001_initial.py` (TeacherProfile, JefeDeCasaAssignment, ProfileEditLog).
3. Agregar campos a `StudentProfile` → `0004_studentprofile_extend.py`.
4. Correr `migrate` y verificar con `0003_...` existente.
5. Cargar datos de ejemplo con `management/commands/seed_perfiles.py`.
