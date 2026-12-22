from django.urls import path
from . import views

urlpatterns = [
    path("", views.panelinicial, name="panelinicial"),
    path("panelinicial/", views.panelinicial, name="panelinicial_ruta"),
    path("cerrar-sesion/", views.cerrar_sesion, name="cerrar_sesion"),
    

]
    