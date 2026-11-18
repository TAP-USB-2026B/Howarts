"""Modelos del dominio de Hogwarts.

Cada entidad puede vivir en su propio módulo, por ejemplo:
    from .student import Student
    from .house import House
"""

from .student import StudentProfile
from .exams import (
    ExamAuditLog, ExamRegistration, ExamRequirement, ExamResult, ExamSession,
    ExamSubject, ExamType, ProfessionalPath, ProfessionalRequirement,
    StudentCertification, SubjectEligibility,
)

