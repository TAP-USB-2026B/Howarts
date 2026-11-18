from django.conf import settings
from django.core.exceptions import ValidationError
from django.db import models


def validate_score(value):
    if value is None or value < 0 or value > 100:
        raise ValidationError('El puntaje debe estar entre 0 y 100.')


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


class ExamType(models.Model):
    code = models.CharField(max_length=10, unique=True)
    name = models.CharField(max_length=100)


class ExamSession(models.Model):
    SESSION_STATES = (
        ('BORRADOR', 'Borrador'), ('ABIERTA', 'Abierta'), ('CERRADA', 'Cerrada'),
        ('EN_EVALUACION', 'En evaluación'), ('PUBLICADA', 'Publicada'), ('ANULADA', 'Anulada'),
    )
    exam_type = models.ForeignKey(ExamType, on_delete=models.PROTECT, related_name='sessions')
    academic_year = models.CharField(max_length=9)
    registration_open = models.DateField()
    registration_close = models.DateField()
    exam_date = models.DateField()
    publication_date = models.DateField()
    state = models.CharField(max_length=20, choices=SESSION_STATES, default='BORRADOR')


class ExamSubject(models.Model):
    session = models.ForeignKey(ExamSession, on_delete=models.CASCADE, related_name='subjects')
    name = models.CharField(max_length=120)
    theory_weight = models.PositiveSmallIntegerField(default=50)
    practical_weight = models.PositiveSmallIntegerField(default=50)
    minimum_grade = models.CharField(max_length=2, default='A')

    def clean(self):
        if self.theory_weight + self.practical_weight != 100:
            raise ValidationError('La suma de los pesos debe ser 100.')


class ExamRequirement(models.Model):
    subject = models.ForeignKey(ExamSubject, on_delete=models.CASCADE, related_name='requirements')
    description = models.CharField(max_length=255)
    previous_subject = models.CharField(max_length=120, blank=True)
    minimum_grade = models.CharField(max_length=2, blank=True)


class ExamRegistration(models.Model):
    REGISTRATION_STATES = (
        ('INSCRITO', 'Inscrito'), ('CANCELADO', 'Cancelado'), ('PRESENTADO', 'Presentado'),
        ('NO_PRESENTADO', 'No presentado'), ('ANULADO', 'Anulado'),
    )
    student = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='exam_registrations')
    subject = models.ForeignKey(ExamSubject, on_delete=models.CASCADE, related_name='registrations')
    state = models.CharField(max_length=20, choices=REGISTRATION_STATES, default='INSCRITO')
    reason = models.CharField(max_length=255, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('student', 'subject')


class ExamResult(models.Model):
    RESULT_STATES = (
        ('PENDIENTE', 'Pendiente'), ('APROBADO', 'Aprobado'), ('REPROBADO', 'Reprobado'),
        ('NO_PRESENTADO', 'No presentado'), ('ANULADO', 'Anulado'),
    )
    registration = models.OneToOneField(ExamRegistration, on_delete=models.CASCADE, related_name='result')
    theory_score = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True, validators=[validate_score])
    practical_score = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True, validators=[validate_score])
    final_score = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True)
    grade = models.CharField(max_length=2, blank=True)
    state = models.CharField(max_length=20, choices=RESULT_STATES, default='PENDIENTE')
    evaluator = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT, null=True, blank=True, related_name='exam_evaluations')
    observations = models.TextField(blank=True)
    is_published = models.BooleanField(default=False)
    registered_at = models.DateTimeField(auto_now=True)

    def calculate(self):
        if self.theory_score is None or self.practical_score is None:
            raise ValidationError('Se requieren ambos puntajes.')
        subject = self.registration.subject
        final = (self.theory_score * subject.theory_weight + self.practical_score * subject.practical_weight) / 100
        self.final_score = final
        self.grade = grade_for_score(float(final))
        ranks = {'S': 6, 'EE': 5, 'A': 4, 'I': 3, 'D': 2, 'T': 1}
        self.state = 'APROBADO' if ranks[self.grade] >= ranks[subject.minimum_grade] else 'REPROBADO'


class SubjectEligibility(models.Model):
    ELIGIBILITY_STATES = (('HABILITADO', 'Habilitado'), ('NO_HABILITADO', 'No habilitado'), ('PENDIENTE', 'Pendiente'))
    student = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='subject_eligibilities')
    subject_name = models.CharField(max_length=120)
    state = models.CharField(max_length=20, choices=ELIGIBILITY_STATES, default='PENDIENTE')


class ProfessionalPath(models.Model):
    code = models.CharField(max_length=30, unique=True)
    name = models.CharField(max_length=120)
    description = models.TextField(blank=True)


class ProfessionalRequirement(models.Model):
    path = models.ForeignKey(ProfessionalPath, on_delete=models.CASCADE, related_name='requirements')
    subject_name = models.CharField(max_length=120)
    minimum_grade = models.CharField(max_length=2)


class StudentCertification(models.Model):
    student = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='certifications')
    result = models.ForeignKey(ExamResult, on_delete=models.PROTECT, related_name='certifications')
    generated_at = models.DateTimeField(auto_now_add=True)


class ExamAuditLog(models.Model):
    actor = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT, null=True)
    action = models.CharField(max_length=120)
    details = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
