from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login
from django.contrib import messages


def iniciarSesion(request):

    if request.method == 'POST':

        username = request.POST.get('username')
        password = request.POST.get('password')

        # Validar credenciales
        usuario = authenticate(
            request,
            username=username,
            password=password
        )

        if usuario is not None:

            login(request, usuario)

            return redirect('inicio')

        else:

            messages.error(request, 'Usuario o contraseña incorrectos')

    return render(request, 'login/login.html')