from django.shortcuts import render, redirect
from .models import Jugador
from .forms import JugadorForm

from django.shortcuts import get_object_or_404

from django.contrib.auth import authenticate, login, logout
from django.shortcuts import render, redirect 

from django.contrib.auth.decorators import login_required

from django.contrib.auth.models import User

from .models import Jugador, Puntuacion



def lista_jugadores(request):

    jugadores = Jugador.objects.all()
    puntuaciones = Puntuacion.objects.all()

    return render(
        request,
        'jugadores/lista.html',
        {
            'jugadores': jugadores,
            'puntuaciones': puntuaciones
        }
    )

@login_required
def agregar_jugador(request):

    if request.method == "POST":
        formulario = JugadorForm(request.POST)

        if formulario.is_valid():

            jugador = formulario.save(commit=False)

            jugador.creador = request.user

            jugador.save()

            return redirect('lista_jugadores')

    else:
        formulario = JugadorForm()

    return render(request, 'jugadores/agregar.html', {
        'formulario': formulario
    })


def info_jugador(request, id):

    jugador = get_object_or_404(Jugador, id=id)

    puntuaciones = Puntuacion.objects.filter(
        jugador=jugador
    )

    return render(
        request,
        'jugadores/info.html',
        {
            'jugador': jugador,
            'puntuaciones': puntuaciones
        }
    )

@login_required
def eliminar_jugador(request, id):
    jugador = get_object_or_404(Jugador, id=id)
    jugador.delete()
    return redirect('lista_jugadores')

def login_usuario(request):

    if request.method == 'POST':

        username = request.POST['username']
        password = request.POST['password']

        usuario = authenticate(
            request,
            username=username,
            password=password
        )

        if usuario is not None:
            login(request, usuario)
            return redirect('lista_jugadores')

        else:
            return render(
                request,
                'jugadores/login.html',
                {'error': 'Usuario o contraseña incorrectos'}
            )

    return render(request, 'jugadores/login.html')


@login_required
def puntuar_jugador(request, id):

    jugador = get_object_or_404(Jugador, id=id)

    if request.method == 'POST':

        valor = request.POST['puntuacion']

        Puntuacion.objects.update_or_create(
            usuario=request.user,
            jugador=jugador,
            defaults={
                'puntuacion': valor
            }
        )

        return redirect('lista_jugadores')

    return render(
        request,
        'jugadores/puntuar.html',
        {'jugador': jugador}
    )


def logout_usuario(request):
    logout(request)
    return redirect('login')


def registro_usuario(request):

    if request.method == 'POST':

        username = request.POST['username']
        email = request.POST['email']
        password = request.POST['password']

        if User.objects.filter(username=username).exists():

            return render(
                request,
                'jugadores/registro.html',
                {'error': 'El usuario ya existe'}
            )

        User.objects.create_user(
            username=username,
            email=email,
            password=password
        )

        return redirect('login')

    return render(request, 'jugadores/registro.html')

def index(request):
    return render(request, 'index.html')



@login_required
def editar_jugador(request, id):      

    jugador = get_object_or_404(Jugador, id=id)

    if request.method == 'POST':
        formulario = JugadorForm(
            request.POST,
            instance=jugador  
        )

        if formulario.is_valid():
            formulario.save()
            return redirect('lista_jugadores')

    else:
        formulario = JugadorForm(instance=jugador)

    return render(
        request,
        'jugadores/editar.html',
        {'formulario': formulario}
    )


