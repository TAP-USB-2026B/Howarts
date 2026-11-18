from django.test import SimpleTestCase, TestCase

from .models import ExamSubject
from .models.exams import grade_for_score


class GradeScaleTests(SimpleTestCase):
    def test_grade_ranges(self):
        cases = ((100, 'S'), (95, 'S'), (94, 'EE'), (85, 'EE'), (84, 'A'), (70, 'A'),
                 (69, 'I'), (60, 'I'), (59, 'D'), (40, 'D'), (39, 'T'), (0, 'T'))
        for score, expected in cases:
            with self.subTest(score=score):
                self.assertEqual(grade_for_score(score), expected)


class ExamSubjectTests(SimpleTestCase):
    def test_weights_must_sum_one_hundred(self):
        subject = ExamSubject(theory_weight=60, practical_weight=40)
        subject.clean()
