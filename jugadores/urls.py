from django.urls import path
from . import views


urlpatterns = [
    path('', views.index, name='index'),

    path('jugadores/', views.lista_jugadores, name='lista_jugadores'),
    path('agregar/', views.agregar_jugador, name='agregar_jugador'),
    path('eliminar/<int:id>/', views.eliminar_jugador, name='eliminar_jugador'),


    path('login/', views.login_usuario, name='login'),
    path('logout/', views.logout_usuario, name='logout'),
    path('registro/', views.registro_usuario, name='registro'),

    path('editar/<int:id>/', views.editar_jugador, name='editar_jugador'),

    path('puntuar/<int:id>/',views.puntuar_jugador,name='puntuar_jugador'),

    path('info/<int:id>/', views.info_jugador, name='info_jugador'),
    ]

