from django.urls import path
from . import views

urlpatterns = [

    path('', views.home, name='home'),

    path('login/', views.login_page, name='login'),

    path('register/', views.register_page, name='register'),

    path('dashboard/', views.dashboard, name='dashboard'),

    path('subjects/', views.subjects, name='subjects'),

    path('matematica/', views.matematica, name='matematica'),

    path('porcentagem/', views.porcentagem, name='porcentagem'),

    path(
        'concluir-porcentagem/',
        views.concluir_porcentagem,
        name='concluir_porcentagem'
    ),

    path('fracoes/', views.fracoes, name='fracoes'),

    path(
        'concluir-fracoes/',
        views.concluir_fracoes,
        name='concluir_fracoes'
    ),

]
