from django.contrib.auth.hashers import make_password
from django.db import migrations


USERS = [
    ('director@howarts.edu.uk', 'Director', 'director'),
    ('subdirector@howarts.edu.uk', 'Subdirector', 'subdirector'),
    ('profesor@howarts.edu.uk', 'Profesor', 'profesor'),
    ('jefecasa@howarts.edu.uk', 'Jefe de Casa', 'jefe_casa'),
    ('prefecto@howarts.edu.uk', 'Prefecto', 'prefecto'),
    ('bibliotecario@howarts.edu.uk', 'Bibliotecario', 'bibliotecario'),
    ('conserje@howarts.edu.uk', 'Conserje', 'conserje'),
    ('enfermero@howarts.edu.uk', 'Enfermero', 'enfermero'),
    ('estudiante@howarts.edu.uk', 'Estudiante', 'estudiante'),
]


def create_portal_users(apps, schema_editor):
    User = apps.get_model('auth', 'User')
    Group = apps.get_model('auth', 'Group')
    password = make_password('12345678')

    for email, name, role in USERS:
        group, _ = Group.objects.get_or_create(name=role)
        user, created = User.objects.get_or_create(
            username=email,
            defaults={
                'email': email,
                'first_name': name,
                'password': password,
                'is_active': True,
            },
        )
        if created:
            user.groups.add(group)


def remove_portal_users(apps, schema_editor):
    User = apps.get_model('auth', 'User')
    Group = apps.get_model('auth', 'Group')
    usernames = [email for email, _, _ in USERS]
    User.objects.filter(username__in=usernames).delete()
    Group.objects.filter(name__in=[role for _, _, role in USERS]).delete()


class Migration(migrations.Migration):
    dependencies = [
        ('auth', '0012_alter_user_first_name_max_length'),
    ]

    operations = [
        migrations.RunPython(create_portal_users, remove_portal_users),
    ]
