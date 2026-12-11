from django.urls import path
from .views import *

#Rutas para la página web de la app de login
urlpatterns = [
    path('', iniciarSesion),
]