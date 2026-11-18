"""
URL configuration for Howarts_app project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from django.views.generic import TemplateView
from .views import (
    dashboard, exam_detail, exam_evaluate, exams_index, exam_manage, exam_publish,
    exam_register, exam_results, favicon, house_detail, houses_index, login_view, logout_view,
)

urlpatterns = [
    path('', TemplateView.as_view(template_name='landing.html'), name='landing'),
    path('login/', login_view, name='login'),
    path('dashboard/', dashboard, name='dashboard'),
    path('logout/', logout_view, name='logout'),
    path('casas/<slug:house>/', house_detail, name='house_detail'),
    path('casas/', houses_index, name='houses_index'),
    path('favicon.ico', favicon, name='favicon'),
    path('admin/', admin.site.urls),
    path('evaluacion/', exams_index, name='exam_index'),
    path('evaluacion/<int:session_id>/', exam_detail, name='exam_detail'),
    path('evaluacion/materia/<int:subject_id>/registrar/', exam_register, name='exam_register'),
    path('evaluacion/resultados/', exam_results, name='exam_results'),
    path('evaluacion/gestionar/', exam_manage, name='exam_manage'),
    path('evaluacion/resultado/<int:result_id>/publicar/', exam_publish, name='exam_publish'),
    path('evaluacion/inscripcion/<int:registration_id>/evaluar/', exam_evaluate, name='exam_evaluate'),
]
