
from django.urls import path
from . import views

urlpatterns = [
    
    path('', views.login_view, name='login'),
    path('panel/', views.panel, name='panel'),
    path('logout/', views.cerrar_sesion, name="logout"),
    path('check-in/', views.check_in, name='check_in'),
    path('Historial/', views.Historial, name='Historial'),
]
