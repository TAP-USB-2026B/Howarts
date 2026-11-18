from datetime import date, timedelta
from django.db import migrations


def seed_exam_data(apps, schema_editor):
    User = apps.get_model('auth', 'User')
    StudentProfile = apps.get_model('Howarts_app', 'StudentProfile')
    main_student = User.objects.filter(username='estudiante@howarts.edu.uk').first()
    if main_student:
        StudentProfile.objects.filter(user_id=main_student.id).update(academic_year=7)

    ExamType = apps.get_model('Howarts_app', 'ExamType')
    ExamSession = apps.get_model('Howarts_app', 'ExamSession')
    ExamSubject = apps.get_model('Howarts_app', 'ExamSubject')
    ProfessionalPath = apps.get_model('Howarts_app', 'ProfessionalPath')
    ProfessionalRequirement = apps.get_model('Howarts_app', 'ProfessionalRequirement')

    timo, _ = ExamType.objects.get_or_create(code='TIMO', defaults={'name': 'Títulos Indispensables de Magia Ordinaria'})
    extasis, _ = ExamType.objects.get_or_create(code='EXTASIS', defaults={'name': 'Exámenes Terribles de Alta Sabiduría e Invocaciones Secretas'})

    today = date.today()
    timo_session, _ = ExamSession.objects.get_or_create(
        exam_type=timo,
        academic_year='2026-2027',
        defaults={
            'registration_open': today - timedelta(days=10),
            'registration_close': today + timedelta(days=30),
            'exam_date': today + timedelta(days=45),
            'publication_date': today + timedelta(days=60),
            'state': 'ABIERTA',
        },
    )
    extasis_session, _ = ExamSession.objects.get_or_create(
        exam_type=extasis,
        academic_year='2026-2027',
        defaults={
            'registration_open': today - timedelta(days=5),
            'registration_close': today + timedelta(days=45),
            'exam_date': today + timedelta(days=60),
            'publication_date': today + timedelta(days=75),
            'state': 'ABIERTA',
        },
    )

    for name in ('Transformaciones', 'Encantamientos', 'Pociones', 'Defensa Contra las Artes Oscuras'):
        ExamSubject.objects.get_or_create(session=timo_session, name=name, defaults={'theory_weight': 60, 'practical_weight': 40, 'minimum_grade': 'A'})

    for name in ('Transformaciones', 'Encantamientos', 'Pociones', 'Herbología', 'Defensa Contra las Artes Oscuras'):
        ExamSubject.objects.get_or_create(session=extasis_session, name=name, defaults={'theory_weight': 50, 'practical_weight': 50, 'minimum_grade': 'A'})

    path, _ = ProfessionalPath.objects.get_or_create(code='auror', defaults={'name': 'Auror', 'description': 'Agente especializado en seguridad mágica.'})
    ProfessionalRequirement.objects.get_or_create(path=path, subject_name='Defensa Contra las Artes Oscuras', defaults={'minimum_grade': 'EE'})
    ProfessionalRequirement.objects.get_or_create(path=path, subject_name='Encantamientos', defaults={'minimum_grade': 'A'})
    ProfessionalRequirement.objects.get_or_create(path=path, subject_name='Transformaciones', defaults={'minimum_grade': 'A'})

    path, _ = ProfessionalPath.objects.get_or_create(code='sanador', defaults={'name': 'Sanador', 'description': 'Especialista en medicina mágica.'})
    ProfessionalRequirement.objects.get_or_create(path=path, subject_name='Pociones', defaults={'minimum_grade': 'EE'})
    ProfessionalRequirement.objects.get_or_create(path=path, subject_name='Herbología', defaults={'minimum_grade': 'A'})
    ProfessionalRequirement.objects.get_or_create(path=path, subject_name='Defensa Contra las Artes Oscuras', defaults={'minimum_grade': 'A'})


class Migration(migrations.Migration):
    dependencies = [('Howarts_app', '0004_exam_modules')]
    operations = [migrations.RunPython(seed_exam_data, migrations.RunPython.noop)]
