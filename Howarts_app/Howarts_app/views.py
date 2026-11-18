from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.shortcuts import redirect, render
from django.contrib.auth.decorators import login_required
from django.core.exceptions import PermissionDenied, ValidationError
from django.db import transaction
from django.http import Http404
from pathlib import Path
from django.conf import settings
from django.http import FileResponse
from django.contrib.messages import get_messages

from .models import ExamRegistration, ExamResult, ExamSession, ExamSubject, ProfessionalPath
from .services import can_manage_exams, professional_status, publish_result, register_student, save_result

ROLE_DATA = {
    'director': {'label': 'Director', 'description': 'Control total del sistema', 'modules': ['Estudiantes', 'Profesores', 'Casas', 'Materias', 'Biblioteca', 'TIMO y ÉXTASIS', 'Lechuzas', 'Admisiones', 'Quidditch', 'Enfermería', 'Conserjería', 'Eventos', 'Copa de las Casas']},
    'subdirector': {'label': 'Subdirector', 'description': 'Administración académica', 'modules': ['Estudiantes', 'Profesores', 'Casas', 'Materias', 'Biblioteca', 'TIMO y ÉXTASIS', 'Eventos', 'Copa de las Casas']},
    'profesor': {'label': 'Profesor', 'description': 'Gestión académica y disciplinaria', 'modules': ['Estudiantes', 'Materias', 'Biblioteca', 'TIMO y ÉXTASIS', 'Eventos']},
    'jefe_casa': {'label': 'Jefe de Casa', 'description': 'Administración de una casa específica', 'modules': ['Estudiantes', 'Mi Casa', 'Puntos de la Casa', 'Eventos', 'Quidditch']},
    'prefecto': {'label': 'Prefecto', 'description': 'Registro y reporte disciplinario', 'modules': ['Estudiantes', 'Reportes disciplinarios', 'Mi Casa', 'Eventos']},
    'bibliotecario': {'label': 'Bibliotecario', 'description': 'Administración bibliotecaria', 'modules': ['Catálogo de libros', 'Préstamos', 'Sección restringida', 'Estudiantes']},
    'conserje': {'label': 'Conserje', 'description': 'Administración operativa y vigilancia', 'modules': ['Instalaciones', 'Eventos', 'Reportes', 'Comunicaciones']},
    'enfermero': {'label': 'Enfermero', 'description': 'Gestión médica', 'modules': ['Enfermería', 'Estudiantes', 'Citas médicas', 'Reportes']},
    'estudiante': {'label': 'Estudiante', 'description': 'Portal académico y vida escolar', 'modules': ['Mis materias', 'Mi horario', 'TIMO y ÉXTASIS', 'Calificaciones', 'Biblioteca', 'Eventos', 'Quidditch', 'Copa de las Casas']},
}

HOUSE_DATA = {
    'gryffindor': {'name': 'Gryffindor', 'values': 'Valentía · Audacia · Determinación', 'why': 'Para quienes actúan con el corazón, enfrentan lo difícil y convierten cada desafío en una oportunidad para crecer.', 'representatives': 'Líderes, exploradores y defensores de su comunidad.', 'accent': '#8b2f2f'},
    'hufflepuff': {'name': 'Hufflepuff', 'values': 'Lealtad · Paciencia · Justicia', 'why': 'Para quienes creen que el esfuerzo constante, la empatía y la amistad son formas extraordinarias de magia.', 'representatives': 'Mentores, constructores de comunidad y aliados incansables.', 'accent': '#b18a28'},
    'ravenclaw': {'name': 'Ravenclaw', 'values': 'Ingenio · Curiosidad · Creatividad', 'why': 'Para mentes inquietas que encuentran belleza en las preguntas y disfrutan transformar ideas en descubrimientos.', 'representatives': 'Inventores, investigadores y pensadores originales.', 'accent': '#285a77'},
    'slytherin': {'name': 'Slytherin', 'values': 'Ambición · Astucia · Liderazgo', 'why': 'Para quienes tienen una visión clara, saben planear su camino y no temen aspirar a grandes logros.', 'representatives': 'Estrategas, líderes y personas de propósito firme.', 'accent': '#2d6b50'},
}

def login_view(request):
    if request.method == 'GET':
        list(get_messages(request))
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

def favicon(request):
    return FileResponse(open(Path(settings.BASE_DIR) / 'static' / 'favicon.ico', 'rb'), content_type='image/png')

def _role_name(user):
    return next((group.name for group in user.groups.all() if group.name in ROLE_DATA), 'estudiante')

def _dashboard_role_context(user):
    role = _role_name(user)
    context = ROLE_DATA[role] | {'key': role}
    student_house = None
    if role == 'estudiante' and hasattr(user, 'student_profile'):
        profile = user.student_profile
        student_house = {'key': profile.house, 'label': profile.get_house_display(), 'image': f'images/{profile.house}.png'}
    return context, student_house

@login_required
def exams_index(request):
    role, student_house = _dashboard_role_context(request.user)
    sessions = ExamSession.objects.select_related('exam_type').order_by('-academic_year', '-exam_date')
    if hasattr(request.user, 'student_profile'):
        registrations = ExamRegistration.objects.filter(student=request.user).select_related('subject__session__exam_type', 'result')
    else:
        registrations = ExamRegistration.objects.none()
    return render(request, 'exams/index.html', {
        'user_name': request.user.get_full_name() or request.user.username,
        'role': role,
        'student_house': student_house,
        'sessions': sessions,
        'registrations': registrations,
        'can_publish': can_manage_exams(request.user),
    })

@login_required
def exam_detail(request, session_id):
    role, student_house = _dashboard_role_context(request.user)
    session = ExamSession.objects.select_related('exam_type').filter(id=session_id).first()
    if not session:
        raise Http404
    subjects = session.subjects.all()
    return render(request, 'exams/detail.html', {
        'user_name': request.user.get_full_name() or request.user.username,
        'role': role,
        'student_house': student_house,
        'session': session,
        'subjects': subjects,
    })

@login_required
@transaction.atomic
def exam_register(request, subject_id):
    subject = ExamSubject.objects.select_related('session__exam_type').filter(id=subject_id).first()
    if not subject:
        raise Http404
    if request.method == 'POST':
        try:
            register_student(request.user, subject)
            messages.success(request, 'Inscripción registrada correctamente.')
        except ValidationError as error:
            messages.error(request, '; '.join(error.messages))
        except PermissionDenied as error:
            messages.error(request, str(error))
    return redirect('exam_detail', session_id=subject.session_id)

@login_required
def exam_results(request):
    role, student_house = _dashboard_role_context(request.user)
    if not hasattr(request.user, 'student_profile'):
        raise PermissionDenied
    results = ExamResult.objects.filter(registration__student=request.user).select_related(
        'registration__subject__session__exam_type', 'registration__subject'
    ).order_by('-registered_at')
    return render(request, 'exams/results.html', {
        'user_name': request.user.get_full_name() or request.user.username,
        'role': role,
        'student_house': student_house,
        'results': results,
        'professional_status': professional_status(request.user),
    })

@login_required
def exam_evaluate(request, registration_id):
    role, student_house = _dashboard_role_context(request.user)
    if role['key'] not in ('director', 'subdirector', 'profesor') and not request.user.is_superuser:
        raise PermissionDenied
    registration = ExamRegistration.objects.select_related('subject__session__exam_type', 'student').filter(id=registration_id).first()
    if not registration:
        raise Http404
    result, _ = ExamResult.objects.get_or_create(registration=registration)
    if request.method == 'POST':
        try:
            save_result(request.user, result, request.POST.get('theory_score'), request.POST.get('practical_score'), request.POST.get('observations', ''))
            messages.success(request, 'Resultado registrado correctamente.')
        except (ValidationError, PermissionDenied) as error:
            messages.error(request, getattr(error, 'messages', [str(error)])[0] if hasattr(error, 'messages') else str(error))
        return redirect('exam_evaluate', registration_id=registration.id)
    return render(request, 'exams/evaluate.html', {
        'user_name': request.user.get_full_name() or request.user.username,
        'role': role,
        'student_house': student_house,
        'registration': registration,
        'result': result,
    })

@login_required
def exam_manage(request):
    role, student_house = _dashboard_role_context(request.user)
    if not can_manage_exams(request.user) and role['key'] != 'profesor' and not request.user.is_superuser:
        raise PermissionDenied
    registrations = ExamRegistration.objects.select_related('student', 'subject__session__exam_type', 'result').order_by('-created_at')
    if role['key'] == 'profesor' and not request.user.is_superuser:
        registrations = registrations.filter(subject__session__state__in=('ABIERTA', 'EN_EVALUACION'))
    return render(request, 'exams/manage.html', {
        'user_name': request.user.get_full_name() or request.user.username,
        'role': role,
        'student_house': student_house,
        'registrations': registrations,
    })

@login_required
def exam_publish(request, result_id):
    if request.method != 'POST':
        raise PermissionDenied
    result = ExamResult.objects.filter(id=result_id).first()
    if not result:
        raise Http404
    try:
        publish_result(request.user, result)
        messages.success(request, 'Resultado publicado correctamente.')
    except (ValidationError, PermissionDenied) as error:
        messages.error(request, getattr(error, 'messages', [str(error)])[0] if hasattr(error, 'messages') else str(error))
    return redirect('exam_manage')
