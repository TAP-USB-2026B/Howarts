## 1. Estructura de la app

- [ ] 1.1 Crear la app `hospital_wing` con carpetas `models/`, `controllers/`, `services/`, `templates/hospital_wing/`, `tests/` y `urls.py`
- [ ] 1.2 Registrar `hospital_wing` en `INSTALLED_APPS` e incluir sus URLs bajo `/enfermeria/` en `urls.py`
- [ ] 1.3 Crear el modelo abstracto `RegistroClinico` (creado_por, creado_en, actualizado_en)

## 2. Modelos y migraciones

- [ ] 2.1 Crear `HistoriaMedica` (1–1 con `StudentProfile`) en su propio archivo
- [ ] 2.2 Crear `Cita` con `TextChoices` de estado y relación con estudiante y Enfermero
- [ ] 2.3 Crear `Atencion` (tipo con `TextChoices`, `OneToOneField` opcional a `Cita`) y `AnotacionAtencion`
- [ ] 2.4 Crear `Hospitalizacion` con restricción de una sola hospitalización abierta por historia y alta ≥ ingreso
- [ ] 2.5 Crear `Medicamento` (con `CheckConstraint` stock ≥ 0 y stock mínimo ≥ 0) y `EntregaMedicamento`
- [ ] 2.6 Crear `Incapacidad` con `CheckConstraint` fecha_fin ≥ fecha_inicio
- [ ] 2.7 Crear `AccesoHistoria` (usuario, fecha, acción)
- [ ] 2.8 Exportar los modelos en `models/__init__.py` y generar la migración inicial

## 3. Permisos y privacidad

- [ ] 3.1 Implementar `services/permisos.py` con la matriz de roles de la §3 (enfermero, director, subdirector, jefe_casa, profesor, estudiante, sin acceso)
- [ ] 3.2 Implementar proyecciones sin datos clínicos para jefe de casa, profesor y subdirector
- [ ] 3.3 Proteger todas las vistas con `@login_required` y devolver 403 con `PermissionDenied` según el servicio

## 4. Historia médica

- [ ] 4.1 Búsqueda de estudiantes por nombre y casa para el Enfermero
- [ ] 4.2 Vista de historia: creación vacía en la primera apertura, edición solo para Enfermero, lectura para el estudiante dueño
- [ ] 4.3 Registrar `AccesoHistoria` en cada consulta y edición
- [ ] 4.4 Mostrar alergias y condiciones crónicas resaltadas en el formulario de atención

## 5. Citas

- [ ] 5.1 Formulario de solicitud de cita del estudiante (motivo obligatorio, sin fechas pasadas)
- [ ] 5.2 Servicio de transiciones de estado y vistas de confirmar, reprogramar y cancelar para el Enfermero
- [ ] 5.3 Marcar como atendida creando la atención vinculada y redirigiendo a su formulario
- [ ] 5.4 Cancelación por el estudiante de sus citas no atendidas y listado "Mis citas"
- [ ] 5.5 Agenda del día y de la semana del Enfermero

## 6. Atención y hospitalización

- [ ] 6.1 Registro de atención desde cita y como urgencia
- [ ] 6.2 Anotaciones de corrección; sin borrado en vistas ni en el admin
- [ ] 6.3 Ingreso y alta de hospitalización (alta con fecha y nota obligatorias)
- [ ] 6.4 Lista de hospitalizados actuales para el Enfermero (la vista del jefe de casa está en 13.2)

## 7. Medicamentos

- [ ] 7.1 CRUD del catálogo de medicamentos y pociones (solo Enfermero)
- [ ] 7.2 Servicio `entregar` con `transaction.atomic`, `select_for_update` y descuento con `F()`
- [ ] 7.3 Formulario de entregas dentro de la atención
- [ ] 7.4 Cálculo de alertas de stock bajo

## 8. Incapacidades

- [ ] 8.1 Emisión de incapacidades por el Enfermero con validación de fechas
- [ ] 8.2 Proyección de incapacidades vigentes sin diagnóstico (estudiante, fechas, recomendaciones), reutilizable por profesor y jefe de casa (sus listas filtradas están en 13.3 y 13.4)
- [ ] 8.3 Vista "Mis incapacidades" del estudiante

## 9. Reportes, dashboard y auditoría

- [ ] 9.1 Bloque de enfermería en el dashboard del rol `enfermero` (citas de hoy, hospitalizados, stock bajo)
- [ ] 9.2 Reportes por tipo, casa y periodo, hospitalizaciones y consumo, con filtros de fecha y casa
- [ ] 9.3 Función `totales()` sin datos individuales para el Subdirector y el módulo 12
- [ ] 9.4 Vista de auditoría de una historia para Director y Enfermero; admin de auditoría en solo lectura

## 10. Interfaz e integración

- [ ] 10.1 Plantillas que extienden `base.html` (AdminLTE 4), en español, con etiquetas accesibles y responsive
- [ ] 10.2 Actualizar los enlaces del menú del grupo `enfermero` en `ROLE_DATA`
- [ ] 10.3 Crear el hook `services/notificaciones.py::notificar` (sin envío real) para el módulo 10

## 11. Pruebas

- [ ] 11.1 Pruebas de permisos: cada rol de la §3 accede solo a lo suyo y el resto recibe 403 (el alcance por casa y por estudiantes asignados se prueba en 13.5)
- [ ] 11.2 Pruebas de privacidad: el diagnóstico no aparece en el HTML de profesor, jefe de casa ni subdirector
- [ ] 11.3 Pruebas de citas: fechas pasadas, transiciones válidas e inválidas, cancelación por el estudiante
- [ ] 11.4 Pruebas de stock: entrega mayor al stock rechazada, stock nunca negativo, alerta de stock bajo
- [ ] 11.5 Pruebas de incapacidades (fin ≥ inicio, vigencia) y hospitalizaciones (una abierta, alta con nota)
- [ ] 11.6 Pruebas de inmutabilidad de atenciones y de auditoría no editable

## 12. Datos de ejemplo y documentación

- [ ] 12.1 Comando `seed_enfermeria` con datos ficticios (historias, citas, atenciones, medicamentos)
- [ ] 12.2 README del módulo con rutas, roles y el hook de notificaciones
- [ ] 12.3 Ejecutar `openspec validate agregar-modulo-enfermeria --strict` y abrir el PR a `devops`

## 13. Abiertas — dependen de Estudiantes y permisos (módulo 2)

> Se cierran cuando el módulo 2 (`feature/estudiantes-profesores`) esté integrado en `devops` con el contrato indicado en `design.md` → Dependencias abiertas.

- [ ] 13.1 [DEP-ENF-01] Implementar `casa_de_jefe(usuario)` en `services/permisos.py` con el contrato del módulo 2 (casa asignada al jefe de casa)
- [ ] 13.2 [DEP-ENF-01] Vista de hospitalizados de su casa para el jefe de casa, sin motivo, tipo ni diagnóstico
- [ ] 13.3 [DEP-ENF-01] Lista de incapacidades vigentes de su casa para el jefe de casa, con la proyección de 8.2
- [ ] 13.4 [DEP-ENF-02] Implementar `estudiantes_de_profesor(usuario)` en `services/permisos.py` y la lista de incapacidades vigentes de sus estudiantes para el profesor
- [ ] 13.5 [DEP-ENF-01, DEP-ENF-02] Pruebas de alcance: el jefe de casa solo ve su casa y el profesor solo a sus estudiantes
- [ ] 13.6 [DEP-ENF-01, DEP-ENF-02] Ampliar `seed_enfermeria` con un jefe de casa y un profesor que tengan asignaciones del módulo 2
- [ ] 13.7 [DEP-ENF-01, DEP-ENF-02] Quitar la marca "Dependencia abierta" de los requisitos cerrados y marcar la dependencia como "Cerrada" en `design.md`
