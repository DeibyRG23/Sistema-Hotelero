
from django.urls import path
from . import views

urlpatterns = [
    
    path('Check-in/', views.check_in, name='check_in'),
   
]
