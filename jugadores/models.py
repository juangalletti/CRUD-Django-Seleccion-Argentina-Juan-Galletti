from django.db import models
from django.contrib.auth.models import User

class Jugador(models.Model):
    nombre = models.CharField(max_length=50)
    apellido = models.CharField(max_length=50)
    edad = models.IntegerField()
    posicion = models.CharField(max_length=30)
    club = models.CharField(max_length=50)

    creador = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        null=True,
        blank=True
    )

    def __str__(self):
        return f"{self.nombre} {self.apellido}"
    
class Puntuacion(models.Model):
    usuario = models.ForeignKey(User, on_delete=models.CASCADE)
    jugador = models.ForeignKey(Jugador, on_delete=models.CASCADE)
    puntuacion = models.IntegerField()

    class Meta:
        unique_together = ('usuario', 'jugador')

    def __str__(self):
        return f"{self.usuario.username} - {self.jugador} - {self.puntuacion}"