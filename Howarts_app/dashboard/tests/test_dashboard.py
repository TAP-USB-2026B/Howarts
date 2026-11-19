"""Pruebas del Módulo 12 (tasks.md, grupo 7).

Las migraciones de Howarts_app ya crean los usuarios del portal
(director@…, bibliotecario@…, estudiante@… y un estudiante por casa), así que
las pruebas los reutilizan.
"""

from unittest import mock

from django.contrib.auth.models import Group, User
from django.db import connection
from django.test import TestCase
from django.test.utils import CaptureQueriesContext
from django.urls import reverse

from Howarts_app.models import StudentProfile
from dashboard.providers.biblioteca import ProveedorBiblioteca
from dashboard.roles import WIDGETS_POR_ROL

DOMINIO = '@howarts.edu.uk'


def usuario(nombre):
    return User.objects.get(username=f'{nombre}{DOMINIO}')


class BaseDashboardTest(TestCase):
    def entrar(self, nombre):
        self.client.force_login(usuario(nombre))

    def claves_indicadores(self, respuesta):
        return [i.clave for i in respuesta.context['panel']['indicadores']]

    def indicador(self, respuesta, clave):
        return next(i for i in respuesta.context['panel']['indicadores'] if i.clave == clave)


class AccesoTest(BaseDashboardTest):
    """7.1 — anónimo redirigido al login."""

    def test_anonimo_panel_redirige_al_login(self):
        r = self.client.get(reverse('dashboard'))
        self.assertEqual(r.status_code, 302)
        self.assertTrue(r['Location'].startswith(reverse('login')))

    def test_anonimo_grafica_y_reporte_redirigen(self):
        for url in ('/dashboard/api/graficas/estudiantes/por_casa/',
                    '/dashboard/reportes/estudiantes/por_casa.csv'):
            r = self.client.get(url)
            self.assertEqual(r.status_code, 302, url)
            self.assertTrue(r['Location'].startswith(reverse('login')), url)

    def test_login_sigue_llevando_al_dashboard(self):
        r = self.client.post(reverse('login'), {'username': 'director' + DOMINIO, 'password': '12345678'})
        self.assertRedirects(r, reverse('dashboard'))


class PanelPorRolTest(BaseDashboardTest):
    """7.2 — cada rol ve solo los widgets de su mapa."""

    ROLES_USUARIO = {
        'director': 'director', 'subdirector': 'subdirector', 'profesor': 'profesor',
        'jefe_casa': 'jefecasa', 'prefecto': 'prefecto', 'bibliotecario': 'bibliotecario',
        'conserje': 'conserje', 'enfermero': 'enfermero', 'estudiante': 'estudiante',
    }

    def test_cada_rol_ve_exactamente_sus_indicadores(self):
        for rol, nombre in self.ROLES_USUARIO.items():
            with self.subTest(rol=rol):
                self.entrar(nombre)
                r = self.client.get(reverse('dashboard'))
                self.assertEqual(r.status_code, 200)
                self.assertEqual(self.claves_indicadores(r), WIDGETS_POR_ROL[rol]['indicadores'])

    def test_bibliotecario_no_ve_la_copa(self):
        self.entrar('bibliotecario')
        r = self.client.get(reverse('dashboard'))
        self.assertNotIn('puntos.clasificacion', self.claves_indicadores(r))

    def test_usuario_sin_grupo_ve_panel_de_estudiante(self):
        User.objects.create_user('sin.grupo' + DOMINIO, password='x12345678')
        self.entrar('sin.grupo')
        r = self.client.get(reverse('dashboard'))
        self.assertEqual(r.context['ctx'].rol, 'estudiante')

    def test_se_mantienen_los_accesos_a_modulos(self):
        self.entrar('enfermero')
        r = self.client.get(reverse('dashboard'))
        for modulo in ('Enfermería', 'Citas médicas', 'Reportes'):
            self.assertContains(r, modulo)


class IndicadoresTest(BaseDashboardTest):
    """7.3, 7.4 y 7.5 — datos reales, sin cifras fijas, "Sin datos" si falta el módulo."""

    def test_total_y_por_casa_coinciden_con_la_base_de_datos(self):
        self.entrar('director')
        r = self.client.get(reverse('dashboard'))
        total = StudentProfile.objects.filter(user__is_active=True).count()
        self.assertEqual(self.indicador(r, 'estudiantes.total').valor, total)

        nuevo = User.objects.create_user('nuevo.huff' + DOMINIO, password='x12345678')
        StudentProfile.objects.create(user=nuevo, house='hufflepuff')
        r = self.client.get(reverse('dashboard'))
        self.assertEqual(self.indicador(r, 'estudiantes.total').valor, total + 1)
        detalle = dict(self.indicador(r, 'estudiantes.por_casa').detalle)
        self.assertEqual(detalle['Hufflepuff'],
                         StudentProfile.objects.filter(house='hufflepuff').count())

    def test_no_hay_cifras_fijas_en_el_panel(self):
        self.entrar('director')
        contenido = self.client.get(reverse('dashboard')).content.decode()
        for cifra in ('1,248', '482 pts', '455 pts', '421 pts', '398 pts', 'Eventos este año', 'Mensajes nuevos'):
            self.assertNotIn(cifra, contenido)

    def test_modulo_no_disponible_muestra_sin_datos(self):
        self.entrar('bibliotecario')
        with mock.patch.object(ProveedorBiblioteca, 'disponible', return_value=False):
            r = self.client.get(reverse('dashboard'))
        self.assertEqual(r.status_code, 200)
        self.assertTrue(all(i.sin_datos for i in r.context['panel']['indicadores']))
        self.assertContains(r, 'Sin datos')

    def test_copa_sin_modulo_de_puntos_no_inventa_puntos(self):
        self.entrar('director')
        r = self.client.get(reverse('dashboard'))
        self.assertTrue(self.indicador(r, 'puntos.clasificacion').sin_datos)


class FiltrosTest(BaseDashboardTest):
    """7.6 y validaciones de periodo y casa."""

    def test_estudiante_no_puede_ver_otra_casa(self):
        self.entrar('estudiante.gryffindor')
        r = self.client.get(reverse('dashboard'), {'casa': 'slytherin'})
        self.assertEqual(r.context['ctx'].casa, 'gryffindor')
        self.assertEqual(self.indicador(r, 'estudiantes.mi_casa').valor, 'Gryffindor')

    def test_director_filtra_por_casa(self):
        self.entrar('director')
        r = self.client.get(reverse('dashboard'), {'casa': 'slytherin'})
        detalle = dict(self.indicador(r, 'estudiantes.por_casa').detalle)
        self.assertEqual(list(detalle), ['Slytherin'])

    def test_casa_inexistente_usa_todas(self):
        self.entrar('director')
        r = self.client.get(reverse('dashboard'), {'casa': 'durmstrang'})
        self.assertIsNone(r.context['ctx'].casa)
        self.assertTrue(r.context['filtros'].errors)

    def test_periodo_invalido_usa_el_periodo_por_defecto(self):
        self.entrar('director')
        r = self.client.get(reverse('dashboard'), {'desde': '2026-12-01', 'hasta': '2026-01-01'})
        ctx = r.context['ctx']
        self.assertLessEqual(ctx.desde, ctx.hasta)
        self.assertEqual((ctx.desde.month, ctx.desde.day, ctx.hasta.month, ctx.hasta.day), (1, 1, 12, 31))
        self.assertContains(r, 'no puede ser mayor')

    def test_periodo_valido_se_aplica(self):
        self.entrar('director')
        r = self.client.get(reverse('dashboard'), {'desde': '2026-03-01', 'hasta': '2026-06-30'})
        self.assertEqual(r.context['ctx'].desde.isoformat(), '2026-03-01')
        self.assertEqual(r.context['ctx'].hasta.isoformat(), '2026-06-30')


class GraficasYReportesTest(BaseDashboardTest):
    """7.7 y 7.8 — permisos y formato de gráficas y reportes."""

    def test_grafica_estudiantes_por_casa(self):
        self.entrar('director')
        r = self.client.get('/dashboard/api/graficas/estudiantes/por_casa/')
        self.assertEqual(r.status_code, 200)
        datos = r.json()
        self.assertEqual(datos['labels'], ['Gryffindor', 'Hufflepuff', 'Ravenclaw', 'Slytherin'])
        self.assertEqual(datos['datasets'][0]['backgroundColor'], ['#740001', '#FFDB00', '#0E1A40', '#1A472A'])
        self.assertFalse(datos['sin_datos'])

    def test_grafica_de_modulo_no_integrado_responde_sin_datos(self):
        self.entrar('director')
        r = self.client.get('/dashboard/api/graficas/puntos/por_casa/')
        self.assertEqual(r.status_code, 200)
        self.assertTrue(r.json()['sin_datos'])

    def test_grafica_fuera_del_rol_es_403(self):
        self.entrar('estudiante')
        r = self.client.get('/dashboard/api/graficas/biblioteca/prestamos_por_mes/')
        self.assertEqual(r.status_code, 403)

    def test_grafica_inexistente_es_404(self):
        self.entrar('director')
        self.assertEqual(self.client.get('/dashboard/api/graficas/estudiantes/no_existe/').status_code, 404)
        self.assertEqual(self.client.get('/dashboard/api/graficas/hogsmeade/x/').status_code, 404)

    def test_reporte_csv_formato_excel(self):
        self.entrar('director')
        r = self.client.get('/dashboard/reportes/estudiantes/por_casa.csv',
                            {'desde': '2026-01-01', 'hasta': '2026-12-31'})
        self.assertEqual(r.status_code, 200)
        self.assertTrue(r['Content-Type'].startswith('text/csv'))
        self.assertIn('por_casa_2026-01-01_2026-12-31.csv', r['Content-Disposition'])
        texto = r.content.decode('utf-8')
        self.assertTrue(texto.startswith('﻿'))
        self.assertIn('Casa;Estudiantes activos', texto)
        self.assertEqual(texto.strip('﻿').strip().count('\n'), 4)  # encabezado + 4 casas

    def test_reporte_csv_respeta_filtro_de_casa(self):
        self.entrar('director')
        texto = self.client.get('/dashboard/reportes/estudiantes/por_casa.csv',
                                {'casa': 'hufflepuff'}).content.decode('utf-8')
        self.assertIn('Hufflepuff;', texto)
        self.assertNotIn('Gryffindor', texto)

    def test_reporte_de_modulo_no_integrado(self):
        self.entrar('bibliotecario')
        with mock.patch.object(ProveedorBiblioteca, 'disponible', return_value=False):
            r = self.client.get('/dashboard/reportes/biblioteca/prestamos.csv')
        self.assertEqual(r.status_code, 200)
        self.assertIn('Sin datos', r.content.decode('utf-8'))

    def test_reporte_fuera_del_rol_es_403(self):
        self.entrar('estudiante')
        self.assertEqual(self.client.get('/dashboard/reportes/biblioteca/prestamos.csv').status_code, 403)
        self.entrar('conserje')
        self.assertEqual(self.client.get('/dashboard/reportes/puntos/copa.csv').status_code, 403)


class PrivacidadYRendimientoTest(BaseDashboardTest):
    """7.9 y 7.10."""

    def test_subdirector_no_ve_enfermeria(self):
        self.entrar('subdirector')
        r = self.client.get(reverse('dashboard'))
        self.assertFalse(any(c.startswith('enfermeria.') for c in self.claves_indicadores(r)))

    def test_solo_director_y_enfermero_tienen_enfermeria(self):
        for rol, widgets in WIDGETS_POR_ROL.items():
            todas = widgets['indicadores'] + widgets['graficas'] + widgets['reportes']
            if any(c.startswith('enfermeria.') for c in todas):
                self.assertIn(rol, {'director', 'enfermero'})

    def test_panel_del_director_usa_pocas_consultas(self):
        grupo = Group.objects.get(name='estudiante')
        for n in range(200):
            u = User.objects.create(username=f'masivo{n}{DOMINIO}')
            u.groups.add(grupo)
            StudentProfile.objects.create(user=u, house=('gryffindor', 'hufflepuff', 'ravenclaw', 'slytherin')[n % 4])
        self.entrar('director')
        with CaptureQueriesContext(connection) as consultas:
            r = self.client.get(reverse('dashboard'))
        self.assertEqual(r.status_code, 200)
        self.assertLess(len(consultas), 25)
