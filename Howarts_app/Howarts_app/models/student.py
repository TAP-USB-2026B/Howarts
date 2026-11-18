from django.conf import settings
from django.db import models


class StudentProfile(models.Model):
    HOUSES = (
        ('gryffindor', 'Gryffindor'),
        ('hufflepuff', 'Hufflepuff'),
        ('ravenclaw', 'Ravenclaw'),
        ('slytherin', 'Slytherin'),
    )

    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='student_profile')
    house = models.CharField(max_length=20, choices=HOUSES)
    academic_year = models.PositiveSmallIntegerField(default=5)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.user.username} · {self.get_house_display()}'
