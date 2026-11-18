from django.contrib import admin

from .models import (
    ExamAuditLog, ExamRegistration, ExamRequirement, ExamResult, ExamSession,
    ExamSubject, ExamType, ProfessionalPath, ProfessionalRequirement,
    StudentCertification, SubjectEligibility,
)


admin.site.register(ExamType)
admin.site.register(ExamSession)
admin.site.register(ExamSubject)
admin.site.register(ExamRequirement)
admin.site.register(ExamRegistration)
admin.site.register(ExamResult)
admin.site.register(SubjectEligibility)
admin.site.register(ProfessionalPath)
admin.site.register(ProfessionalRequirement)
admin.site.register(StudentCertification)
admin.site.register(ExamAuditLog)
