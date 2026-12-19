from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.views.decorators.cache import never_cache
from django.contrib.auth.decorators import login_required



def login_view(request):
  

    if request.method == "POST":
        username = request.POST['username']
        password = request.POST['password']

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect('check_in')
        else:
            return render(request, 'login/login.html', {'error': 'Usuario o contraseña incorrectos'})

    return render(request, 'login/login.html')


@never_cache
def cerrar_sesion(request):
    logout(request)
    request.session.flush()
    return redirect("login")


@never_cache
@login_required(login_url="login")
def panelinicial(request):
    return render(request, "panelinicial/panelinicial.html")


@never_cache
@login_required(login_url="login")
def check_in(request):
    return render(request, "check-in/check_in.html")



def home(request):
    if request.user.is_authenticated:
        return redirect("panelinicial")
    return render(request, "login/login.html")
