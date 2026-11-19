# Módulo 12 — Épicas e historias de usuario: Dashboard, reportes y analítica

## EP-DASH-01 — Panel por rol

**Descripción:** Cada rol entra a un panel propio con la información que necesita para su trabajo.

### HU-DASH-01.1 — Ver mi panel al iniciar sesión
> Como **usuario autenticado** quiero ver, al entrar, un panel con los indicadores de mi rol para saber de un vistazo cómo va lo que me corresponde.

**Criterios de aceptación:**
- Tras el login llego a `/dashboard/` como hoy.
- Veo solo las tarjetas y gráficas definidas para mi rol.
- Sigo viendo los accesos a los módulos de mi rol.

### HU-DASH-01.2 — Panel del Director
> Como **Director** quiero un resumen global del colegio para tomar decisiones.

**Criterios de aceptación:**
- Veo estudiantes activos, estudiantes por casa, Copa de las Casas, préstamos y eventos.
- Puedo filtrar por casa y por periodo.

### HU-DASH-01.3 — Panel del Estudiante
> Como **Estudiante** quiero ver mi casa, su posición en la Copa, mis préstamos y los próximos eventos.

**Criterios de aceptación:**
- La posición de mi casa aparece resaltada.
- Solo veo mis propios préstamos y multas.

---

## EP-DASH-02 — Indicadores desde módulos reales

### HU-DASH-02.1 — Indicadores reales
> Como **Director** quiero que los números del panel salgan de los datos registrados para poder confiar en ellos.

**Criterios de aceptación:**
- Si registro un estudiante nuevo, el total aumenta al recargar.
- No existe ningún número escrito a mano en la plantilla.

### HU-DASH-02.2 — Módulo aún no integrado
> Como **usuario** quiero que, si un módulo todavía no existe, su tarjeta diga "Sin datos" en vez de mostrar un número falso o un error.

**Criterios de aceptación:**
- La tarjeta aparece con el texto "Sin datos".
- El resto del panel funciona normalmente.

---

## EP-DASH-03 — Gráficas

### HU-DASH-03.1 — Ver gráficas de mi rol
> Como **usuario autenticado** quiero ver gráficas de los indicadores de mi rol para entender tendencias.

**Criterios de aceptación:**
- Las gráficas se dibujan con Chart.js a partir de un endpoint JSON.
- Las gráficas de casas usan los colores oficiales de cada casa.
- Si no hay datos, la gráfica muestra un mensaje en lugar de quedar vacía.

---

## EP-DASH-04 — Filtros por periodo y casa

### HU-DASH-04.1 — Filtrar por periodo
> Como **Director, Subdirector o Bibliotecario** quiero filtrar por fechas para comparar periodos.

**Criterios de aceptación:**
- Puedo elegir fecha desde y hasta; por defecto es el año en curso.
- Si "desde" es mayor que "hasta", el sistema muestra un error de validación.

### HU-DASH-04.2 — Filtrar por casa
> Como **Director, Subdirector o Profesor** quiero filtrar por casa para revisar una casa en particular.

**Criterios de aceptación:**
- Puedo elegir Gryffindor, Hufflepuff, Ravenclaw, Slytherin o Todas.
- Un Jefe de Casa, Prefecto o Estudiante no puede ver otra casa aunque cambie el parámetro en la URL.

---

## EP-DASH-05 — Reportes exportables

### HU-DASH-05.1 — Descargar reporte en CSV
> Como **Director, Subdirector o Bibliotecario** quiero descargar un reporte en CSV para trabajarlo en Excel o entregarlo.

**Criterios de aceptación:**
- El archivo respeta los filtros activos.
- El archivo abre bien en Excel con tildes y eñes (UTF-8 con BOM, separador `;`).
- Un rol sin permiso sobre ese reporte recibe 403.
