from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.shortcuts import redirect, render

ROLE_DATA = {
    'director': {'label': 'Director', 'description': 'Control total del sistema', 'modules': ['Estudiantes', 'Profesores', 'Casas', 'Materias', 'Biblioteca', 'TIMO y ÉXTASIS', 'Lechuzas', 'Admisiones', 'Quidditch', 'Enfermería', 'Conserjería', 'Eventos', 'Copa de las Casas']},
    'subdirector': {'label': 'Subdirector', 'description': 'Administración académica', 'modules': ['Estudiantes', 'Profesores', 'Casas', 'Materias', 'Biblioteca', 'TIMO y ÉXTASIS', 'Eventos', 'Copa de las Casas']},
    'profesor': {'label': 'Profesor', 'description': 'Gestión académica y disciplinaria', 'modules': ['Estudiantes', 'Materias', 'Biblioteca', 'TIMO y ÉXTASIS', 'Eventos']},
    'jefe_casa': {'label': 'Jefe de Casa', 'description': 'Administración de una casa específica', 'modules': ['Estudiantes', 'Mi Casa', 'Puntos de la Casa', 'Eventos', 'Quidditch']},
    'prefecto': {'label': 'Prefecto', 'description': 'Registro y reporte disciplinario', 'modules': ['Estudiantes', 'Reportes disciplinarios', 'Mi Casa', 'Eventos']},
    'bibliotecario': {'label': 'Bibliotecario', 'description': 'Administración bibliotecaria', 'modules': ['Catálogo de libros', 'Préstamos', 'Sección restringida', 'Estudiantes']},
    'conserje': {'label': 'Conserje', 'description': 'Administración operativa y vigilancia', 'modules': ['Instalaciones', 'Eventos', 'Reportes', 'Comunicaciones']},
    'enfermero': {'label': 'Enfermero', 'description': 'Gestión médica', 'modules': ['Enfermería', 'Estudiantes', 'Citas médicas', 'Reportes']},
    'estudiante': {'label': 'Estudiante', 'description': 'Portal académico y vida escolar', 'modules': ['Mis materias', 'Mi horario', 'Calificaciones', 'Biblioteca', 'Eventos', 'Quidditch', 'Copa de las Casas']},
}

HOUSE_DATA = {
    'gryffindor': {'name': 'Gryffindor', 'values': 'Valentía · Audacia · Determinación', 'why': 'Para quienes actúan con el corazón, enfrentan lo difícil y convierten cada desafío en una oportunidad para crecer.', 'representatives': 'Líderes, exploradores y defensores de su comunidad.', 'accent': '#8b2f2f'},
    'hufflepuff': {'name': 'Hufflepuff', 'values': 'Lealtad · Paciencia · Justicia', 'why': 'Para quienes creen que el esfuerzo constante, la empatía y la amistad son formas extraordinarias de magia.', 'representatives': 'Mentores, constructores de comunidad y aliados incansables.', 'accent': '#b18a28'},
    'ravenclaw': {'name': 'Ravenclaw', 'values': 'Ingenio · Curiosidad · Creatividad', 'why': 'Para mentes inquietas que encuentran belleza en las preguntas y disfrutan transformar ideas en descubrimientos.', 'representatives': 'Inventores, investigadores y pensadores originales.', 'accent': '#285a77'},
    'slytherin': {'name': 'Slytherin', 'values': 'Ambición · Astucia · Liderazgo', 'why': 'Para quienes tienen una visión clara, saben planear su camino y no temen aspirar a grandes logros.', 'representatives': 'Estrategas, líderes y personas de propósito firme.', 'accent': '#2d6b50'},
}

def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username', '').strip().lower()
        user = authenticate(request, username=username, password=request.POST.get('password', ''))
        if user is not None:
            login(request, user)
            return redirect('dashboard')
        messages.error(request, 'Las credenciales no son válidas.')
    return render(request, 'login.html')

def dashboard(request):
    if not request.user.is_authenticated:
        return redirect('login')
    role = next((group.name for group in request.user.groups.all() if group.name in ROLE_DATA), 'estudiante')
    context = ROLE_DATA[role] | {'key': role}
    student_house = None
    if role == 'estudiante' and hasattr(request.user, 'student_profile'):
        profile = request.user.student_profile
        student_house = {'key': profile.house, 'label': profile.get_house_display(), 'image': f'images/{profile.house}.png'}
    standings = sorted([('Gryffindor', 482), ('Ravenclaw', 455), ('Hufflepuff', 421), ('Slytherin', 398)], key=lambda item: item[1], reverse=True)
    return render(request, 'dashboard.html', {'user_name': request.user.get_full_name() or request.user.username, 'role': context, 'standings': standings, 'student_house': student_house})

def logout_view(request):
    logout(request)
    return redirect('landing')

def house_detail(request, house):
    data = HOUSE_DATA.get(house)
    if data is None:
        return redirect('landing')
    return render(request, 'house_detail.html', {'house': data | {'key': house}})

def houses_index(request):
    return redirect('/#casas')
from pathlib import Path
from django.conf import settings
from django.http import FileResponse

def favicon(request):
    return FileResponse(open(Path(settings.BASE_DIR) / 'static' / 'favicon.ico', 'rb'), content_type='image/png')
