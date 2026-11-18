from django.conf import settings
from django.db import migrations, models
import django.core.validators
import django.db.models.deletion


class Migration(migrations.Migration):
    dependencies = [
        ('Howarts_app', '0003_house_student_examples'),
        migrations.swappable_dependency(settings.AUTH_USER_MODEL),
    ]

    operations = [
        migrations.AddField(
            model_name='studentprofile',
            name='academic_year',
            field=models.PositiveSmallIntegerField(default=5),
        ),
        migrations.CreateModel(
            name='ExamType', fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('code', models.CharField(max_length=10, unique=True)),
                ('name', models.CharField(max_length=100)),
            ],
        ),
        migrations.CreateModel(
            name='ExamSession', fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('academic_year', models.CharField(max_length=9)),
                ('registration_open', models.DateField()),
                ('registration_close', models.DateField()),
                ('exam_date', models.DateField()),
                ('publication_date', models.DateField()),
                ('state', models.CharField(choices=[('BORRADOR', 'Borrador'), ('ABIERTA', 'Abierta'), ('CERRADA', 'Cerrada'), ('EN_EVALUACION', 'En evaluación'), ('PUBLICADA', 'Publicada'), ('ANULADA', 'Anulada')], default='BORRADOR', max_length=20)),
                ('exam_type', models.ForeignKey(on_delete=django.db.models.deletion.PROTECT, related_name='sessions', to='Howarts_app.examtype')),
            ],
        ),
        migrations.CreateModel(
            name='ExamSubject', fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('name', models.CharField(max_length=120)),
                ('theory_weight', models.PositiveSmallIntegerField(default=50)),
                ('practical_weight', models.PositiveSmallIntegerField(default=50)),
                ('minimum_grade', models.CharField(default='A', max_length=2)),
                ('session', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='subjects', to='Howarts_app.examsession')),
            ],
        ),
        migrations.CreateModel(
            name='ExamRequirement', fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('description', models.CharField(max_length=255)),
                ('previous_subject', models.CharField(blank=True, max_length=120)),
                ('minimum_grade', models.CharField(blank=True, max_length=2)),
                ('subject', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='requirements', to='Howarts_app.examsubject')),
            ],
        ),
        migrations.CreateModel(
            name='ExamRegistration', fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('state', models.CharField(choices=[('INSCRITO', 'Inscrito'), ('CANCELADO', 'Cancelado'), ('PRESENTADO', 'Presentado'), ('NO_PRESENTADO', 'No presentado'), ('ANULADO', 'Anulado')], default='INSCRITO', max_length=20)),
                ('reason', models.CharField(blank=True, max_length=255)),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('student', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='exam_registrations', to=settings.AUTH_USER_MODEL)),
                ('subject', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='registrations', to='Howarts_app.examsubject')),
            ],
            options={'unique_together': {('student', 'subject')}},
        ),
        migrations.CreateModel(
            name='ExamResult', fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('theory_score', models.DecimalField(blank=True, decimal_places=2, max_digits=5, null=True)),
                ('practical_score', models.DecimalField(blank=True, decimal_places=2, max_digits=5, null=True)),
                ('final_score', models.DecimalField(blank=True, decimal_places=2, max_digits=5, null=True)),
                ('grade', models.CharField(blank=True, max_length=2)),
                ('state', models.CharField(choices=[('PENDIENTE', 'Pendiente'), ('APROBADO', 'Aprobado'), ('REPROBADO', 'Reprobado'), ('NO_PRESENTADO', 'No presentado'), ('ANULADO', 'Anulado')], default='PENDIENTE', max_length=20)),
                ('observations', models.TextField(blank=True)),
                ('is_published', models.BooleanField(default=False)),
                ('registered_at', models.DateTimeField(auto_now=True)),
                ('evaluator', models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.PROTECT, related_name='exam_evaluations', to=settings.AUTH_USER_MODEL)),
                ('registration', models.OneToOneField(on_delete=django.db.models.deletion.CASCADE, related_name='result', to='Howarts_app.examregistration')),
            ],
        ),
        migrations.CreateModel(
            name='ProfessionalPath', fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('code', models.CharField(max_length=30, unique=True)),
                ('name', models.CharField(max_length=120)),
                ('description', models.TextField(blank=True)),
            ],
        ),
        migrations.CreateModel(
            name='ProfessionalRequirement', fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('subject_name', models.CharField(max_length=120)),
                ('minimum_grade', models.CharField(max_length=2)),
                ('path', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='requirements', to='Howarts_app.professionalpath')),
            ],
        ),
        migrations.CreateModel(
            name='SubjectEligibility', fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('subject_name', models.CharField(max_length=120)),
                ('state', models.CharField(choices=[('HABILITADO', 'Habilitado'), ('NO_HABILITADO', 'No habilitado'), ('PENDIENTE', 'Pendiente')], default='PENDIENTE', max_length=20)),
                ('student', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='subject_eligibilities', to=settings.AUTH_USER_MODEL)),
            ],
        ),
        migrations.CreateModel(
            name='StudentCertification', fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('generated_at', models.DateTimeField(auto_now_add=True)),
                ('result', models.ForeignKey(on_delete=django.db.models.deletion.PROTECT, related_name='certifications', to='Howarts_app.examresult')),
                ('student', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='certifications', to=settings.AUTH_USER_MODEL)),
            ],
        ),
        migrations.CreateModel(
            name='ExamAuditLog', fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('action', models.CharField(max_length=120)),
                ('details', models.TextField(blank=True)),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('actor', models.ForeignKey(null=True, on_delete=django.db.models.deletion.PROTECT, to=settings.AUTH_USER_MODEL)),
            ],
        ),
    ]
