from django.db import migrations, models
import django.db.models.deletion


def assign_initial_house(apps, schema_editor):
    User = apps.get_model('auth', 'User')
    Profile = apps.get_model('Howarts_app', 'StudentProfile')
    student = User.objects.filter(username='estudiante@howarts.edu.uk').first()
    if student:
        Profile.objects.get_or_create(user_id=student.id, defaults={'house': 'gryffindor'})


class Migration(migrations.Migration):
    dependencies = [
        ('Howarts_app', '0001_seed_portal_users'),
    ]

    operations = [
        migrations.CreateModel(
            name='StudentProfile',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('house', models.CharField(choices=[('gryffindor', 'Gryffindor'), ('hufflepuff', 'Hufflepuff'), ('ravenclaw', 'Ravenclaw'), ('slytherin', 'Slytherin')], max_length=20)),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('user', models.OneToOneField(on_delete=django.db.models.deletion.CASCADE, related_name='student_profile', to='auth.user')),
            ],
        ),
        migrations.RunPython(assign_initial_house, migrations.RunPython.noop),
    ]
