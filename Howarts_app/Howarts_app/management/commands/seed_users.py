from django.contrib.auth.models import Group, User
from django.core.management.base import BaseCommand
from Howarts_app.models import StudentProfile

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

class Command(BaseCommand):
    help = 'Crea los usuarios académicos y asigna sus roles.'

    def handle(self, *args, **options):
        for email, name, role in USERS:
            user, created = User.objects.get_or_create(username=email, defaults={'email': email, 'first_name': name})
            if created:
                user.set_password('12345678')
            user.email = email
            user.first_name = name
            user.is_active = True
            user.save()
            group, _ = Group.objects.get_or_create(name=role)
            user.groups.set([group])
            if role == 'estudiante':
                StudentProfile.objects.get_or_create(user=user, defaults={'house': 'gryffindor'})
            self.stdout.write(self.style.SUCCESS(f'{email} → {role}'))
