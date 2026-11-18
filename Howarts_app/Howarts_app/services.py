from datetime import date

from django.core.exceptions import PermissionDenied, ValidationError

from .models import ExamAuditLog, ExamRegistration, ExamResult, ProfessionalRequirement


GRADE_RANK = {'S': 6, 'EE': 5, 'A': 4, 'I': 3, 'D': 2, 'T': 1}


def can_manage_exams(user):
    return user.is_superuser or user.groups.filter(name__in=('director', 'subdirector')).exists()


def can_evaluate(user):
    return user.is_superuser or user.groups.filter(name='profesor').exists()


def register_student(user, subject):
    if not hasattr(user, 'student_profile'):
        raise ValidationError('El usuario no tiene perfil de estudiante.')

    exam_type = subject.session.exam_type.code
    required_year = 5 if exam_type == 'TIMO' else 7
    if user.student_profile.academic_year != required_year:
        raise ValidationError(f'Solo estudiantes de {required_year}º año pueden inscribirse en {exam_type}.')

    session = subject.session
    today = date.today()
    if session.state != 'ABIERTA':
        raise ValidationError('La convocatoria no está abierta.')
    if today < session.registration_open or today > session.registration_close:
        raise ValidationError('El período de inscripción no está vigente.')

    if ExamRegistration.objects.filter(student=user, subject=subject).exists():
        raise ValidationError('Ya existe una inscripción para esta materia.')

    for requirement in subject.requirements.all():
        if requirement.previous_subject:
            approved = ExamResult.objects.filter(
                registration__student=user,
                is_published=True,
                registration__subject__name=requirement.previous_subject,
                state='APROBADO',
            ).exclude(grade='')
            if requirement.minimum_grade and approved.exists():
                approved = approved.filter(grade__in=[grade for grade, rank in GRADE_RANK.items() if rank >= GRADE_RANK[requirement.minimum_grade]])
            if not approved.exists():
                raise ValidationError(f'No se cumple el requisito previo: {requirement.description}')

    registration = ExamRegistration.objects.create(student=user, subject=subject)
    ExamAuditLog.objects.create(actor=user, action='INSCRIPCION_CREADA', details=f'Registro #{registration.id} en {subject.name}')
    return registration


def save_result(user, result, theory_score, practical_score, observations=''):
    if not result.registration.subject.session.subjects.filter(id=result.registration.subject.id).exists():
        raise PermissionDenied('Materia inválida.')
    if not can_evaluate(user) and not user.is_superuser:
        raise PermissionDenied('No tiene permiso para evaluar.')

    try:
        theory_score = float(theory_score)
        practical_score = float(practical_score)
    except (TypeError, ValueError):
        raise ValidationError('Los puntajes deben ser numéricos.')
    if not (0 <= theory_score <= 100 and 0 <= practical_score <= 100):
        raise ValidationError('Los puntajes deben estar entre 0 y 100.')
    if result.is_published:
        raise PermissionDenied('No se puede modificar un resultado publicado.')

    subject = result.registration.subject
    final_score = (theory_score * subject.theory_weight + practical_score * subject.practical_weight) / 100
    result.theory_score = theory_score
    result.practical_score = practical_score
    result.final_score = final_score
    result.grade = grade_for_score(final_score)
    result.evaluator = user
    result.observations = observations
    result.state = 'APROBADO' if GRADE_RANK[result.grade] >= GRADE_RANK[subject.minimum_grade] else 'REPROBADO'
    result.save()
    ExamAuditLog.objects.create(actor=user, action='RESULTADO_REGISTRADO', details=f'Resultado #{result.id}: {result.grade} ({final_score:.2f})')
    return result


def grade_for_score(score):
    if score >= 95:
        return 'S'
    if score >= 85:
        return 'EE'
    if score >= 70:
        return 'A'
    if score >= 60:
        return 'I'
    if score >= 40:
        return 'D'
    return 'T'


def publish_result(user, result):
    if not can_manage_exams(user):
        raise PermissionDenied('Solo Director o Subdirector puede publicar.')
    if result.theory_score is None or result.practical_score is None:
        raise ValidationError('No se puede publicar un resultado incompleto.')
    if result.is_published:
        return result
    result.is_published = True
    result.save(update_fields=('is_published',))
    ExamAuditLog.objects.create(actor=user, action='RESULTADO_PUBLICADO', details=f'Resultado #{result.id}')
    return result


def professional_status(student):
    statuses = []
    for requirement in ProfessionalRequirement.objects.select_related('path').all():
        result = ExamResult.objects.filter(
            registration__student=student,
            is_published=True,
            registration__subject__name=requirement.subject_name,
        ).exclude(grade='').first()
        statuses.append((requirement.path, requirement, result))

    grouped = {}
    for path, requirement, result in statuses:
        grouped.setdefault(path, {'approved': [], 'pending': [], 'eligible': True})
        if result and GRADE_RANK.get(result.grade, 0) >= GRADE_RANK.get(requirement.minimum_grade, 99):
            grouped[path]['approved'].append(requirement.subject_name)
        else:
            grouped[path]['pending'].append(requirement.subject_name)
            grouped[path]['eligible'] = False

    output = []
    for path, data in grouped.items():
        state = 'elegible' if data['eligible'] else ('pendiente' if not data['approved'] else 'no elegible')
        output.append({'path': path, 'approved': data['approved'], 'pending': data['pending'], 'state': state})
    return output
