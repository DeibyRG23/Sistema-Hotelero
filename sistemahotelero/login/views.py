from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout,get_user_model
from django.contrib import messages
from django.contrib.auth.views import PasswordResetView
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.urls import reverse_lazy
from django.contrib.auth.forms import PasswordResetForm
from django.core.exceptions import ValidationError


def login_view(request):
  

    if request.method == "POST":
        username = request.POST['username']
        password = request.POST['password']

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect('panelinicial_ruta')
        else:
            messages.error(request, "Usuario o contraseña incorrectos")
            return redirect("login")

    return render(request, 'login/login.html')

@login_required
def cerrar_sesion(request):
    logout(request)
    return redirect("login")

<<<<<<< HEAD

=======
#Verifica si el correo se encuentra registrado en el sistema

class CustomPasswordResetForm(PasswordResetForm):

    def clean_email(self):
        email = self.cleaned_data.get('email')

        # Busca usuarios activos con contraseña utilizable
        usuarios = list(self.get_users(email))

        if not usuarios:
            raise ValidationError(
                "El correo electrónico no está registrado "
                "o no tiene una cuenta habilitada."
            )

        return email

class CustomPasswordResetView(PasswordResetView):
    form_class = CustomPasswordResetForm


    
def panel(request):
    return render(request, 'core/panel.html')
>>>>>>> edab90e4eaadafe65653e24bcbbb38bbf4a43e8e


def panel(request):
    return render(request, 'panelinical/panelinical.html')

def check_in(request):
    return render(request, 'check-in/check_in.html')



def home(request):
    return render(request, 'login/login.html')

def reset_password(request):
    return render(request,'login/forgot_password.html')