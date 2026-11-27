from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login
from django.contrib.auth.models import User

from .models import Subject, Progress


# HOME
def home(request):
    return render(request, 'tracker/home.html')


# LISTA DE MATÉRIAS
def subjects(request):

    subjects = Subject.objects.all()

    return render(
        request,
        'tracker/subjects.html',
        {
            'subjects': subjects
        }
    )


# LOGIN
def login_page(request):

    if request.method == "POST":

        email = request.POST.get("email")
        password = request.POST.get("password")

        user = authenticate(
            request,
            username=email,
            password=password
        )

        if user is not None:

            login(request, user)

            return redirect("/dashboard/")

    return render(
        request,
        "tracker/login.html"
    )


# CADASTRO
def register_page(request):

    if request.method == "POST":

        email = request.POST.get("email")
        password = request.POST.get("password")

        if not User.objects.filter(username=email).exists():

            User.objects.create_user(
                username=email,
                email=email,
                password=password
            )

        return redirect("/login/")

    return render(
        request,
        "tracker/register.html"
    )


# DASHBOARD
def dashboard(request):

    progresso = 0

    if request.user.is_authenticated:

        progresso = Progress.objects.filter(
            user=request.user,
            completed=True
        ).count()

    return render(
        request,
        "tracker/dashboard.html",
        {
            "progresso": progresso
        }
    )


# MATEMÁTICA
def matematica(request):

    return render(
        request,
        "tracker/matematica.html"
    )


# PORCENTAGEM
def porcentagem(request):

    return render(
        request,
        "tracker/porcentagem.html"
    )


# FRAÇÕES
def fracoes(request):

    return render(
        request,
        "tracker/fracoes.html"
    )


# CONCLUIR PORCENTAGEM
def concluir_porcentagem(request):

    if request.user.is_authenticated:

        Progress.objects.get_or_create(
            user=request.user,
            topic="Porcentagem",
            defaults={
                "completed": True
            }
        )

    return redirect("/dashboard/")


# CONCLUIR FRAÇÕES
def concluir_fracoes(request):

    if request.user.is_authenticated:

        Progress.objects.get_or_create(
            user=request.user,
            topic="Frações",
            defaults={
                "completed": True
            }
        )

    return redirect("/dashboard/")