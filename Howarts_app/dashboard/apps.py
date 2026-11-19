from django.apps import AppConfig


class DashboardConfig(AppConfig):
    """Módulo 12 — Dashboard, reportes y analítica.

    App de solo lectura: no tiene modelos propios. Consulta los datos de los
    demás módulos a través de los proveedores de `dashboard.providers`.
    """

    name = 'dashboard'
    verbose_name = 'Dashboard, reportes y analítica'
