from django.urls import path

from . import views

urlpatterns = [
    # Se conserva el nombre 'dashboard': login_view redirige aquí (RNF-DASH-07).
    path('', views.panel, name='dashboard'),
    path('api/graficas/<slug:proveedor>/<slug:grafica>/', views.grafica_json, name='dashboard_grafica'),
    path('reportes/<slug:proveedor>/<slug:reporte>.csv', views.reporte_csv, name='dashboard_reporte'),
]
