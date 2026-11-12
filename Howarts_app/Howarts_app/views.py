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
        student_house = {'key': profile.house, 'label': profile.get_house_display()}
    standings = sorted([('Gryffindor', 482), ('Ravenclaw', 455), ('Hufflepuff', 421), ('Slytherin', 398)], key=lambda item: item[1], reverse=True)
    return render(request, 'dashboard.html', {'user_name': request.user.get_full_name() or request.user.username, 'role': context, 'standings': standings, 'student_house': student_house})

def logout_view(request):
    logout(request)
    return redirect('landing')
