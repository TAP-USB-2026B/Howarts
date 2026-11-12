from django.contrib.auth.hashers import make_password
from django.db import migrations


EXAMPLES = [
    ('estudiante.gryffindor@howarts.edu.uk', 'Estudiante Gryffindor', 'gryffindor'),
    ('estudiante.hufflepuff@howarts.edu.uk', 'Estudiante Hufflepuff', 'hufflepuff'),
    ('estudiante.ravenclaw@howarts.edu.uk', 'Estudiante Ravenclaw', 'ravenclaw'),
    ('estudiante.slytherin@howarts.edu.uk', 'Estudiante Slytherin', 'slytherin'),
]


def create_examples(apps, schema_editor):
    User = apps.get_model('auth', 'User')
    Group = apps.get_model('auth', 'Group')
    Profile = apps.get_model('Howarts_app', 'StudentProfile')
    group, _ = Group.objects.get_or_create(name='estudiante')
    for email, name, house in EXAMPLES:
        user, _ = User.objects.get_or_create(username=email, defaults={
            'email': email, 'first_name': name, 'password': make_password('12345678'), 'is_active': True,
        })
        user.groups.add(group)
        Profile.objects.get_or_create(user_id=user.id, defaults={'house': house})


class Migration(migrations.Migration):
    dependencies = [('Howarts_app', '0002_studentprofile')]
    operations = [migrations.RunPython(create_examples, migrations.RunPython.noop)]
