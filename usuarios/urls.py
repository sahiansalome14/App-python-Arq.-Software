from django.urls import path
from . import views

urlpatterns = [
    path('', views.agregar_persona, name='agregar_persona'),
]
