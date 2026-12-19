from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login

def login_view(request):
  

    if request.method == "POST":
        username = request.POST['username']
        password = request.POST['password']

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect('panelinicial_ruta')
        else:
            return render(request, 'login/login.html', {'error': 'Usuario o contraseña incorrectos'})

    return render(request, 'login/login.html')




def cerrar_sesion(request):
    request.session.flush()
    return redirect("login")

def panel(request):
    return render(request, 'panelinical/panelinical.html')

def check_in(request):
    return render(request, 'check-in/check_in.html')



def home(request):
    return render(request, 'login/login.html')