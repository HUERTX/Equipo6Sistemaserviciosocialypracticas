from django.db import models
from django.contrib.auth.models import User

class HorasServicio(models.Model):
    ESTADOS = [
        ('Pendiente', 'Pendiente'),
        ('Aprobado', 'Aprobado'),
        ('Rechazado', 'Rechazado'),
        ('Liberado', 'Liberado'),
    ]
    
    estudiante = models.ForeignKey(User, on_delete=models.CASCADE, related_name='horas_servicio')
    actividad = models.CharField(max_length=200)
    horas_realizadas = models.PositiveIntegerField()
    fecha = models.DateField()
    estado = models.CharField(max_length=20, choices=ESTADOS, default='Pendiente')

    def __str__(self):
        return f"{self.estudiante.username} - {self.actividad} ({self.horas_realizadas} hrs)"


class InscripcionDigital(models.Model):
    estudiante = models.ForeignKey(User, on_delete=models.CASCADE)
    matricula = models.CharField(max_length=20)
    carrera = models.CharField(max_length=100)
    area_asignada = models.CharField(max_length=100)
    fecha_registro = models.DateTimeField(auto_now_add=True)


class RegistroAsistencia(models.Model):
    estudiante = models.ForeignKey(User, on_delete=models.CASCADE)
    fecha = models.DateField(auto_now_add=True)
    hora_entrada = models.TimeField()
    hora_salida = models.TimeField()


class ComentarioRetroalimentacion(models.Model):
    usuario = models.ForeignKey(User, on_delete=models.CASCADE)
    mensaje = models.TextField()
    fecha = models.DateTimeField(auto_now_add=True)


class Recordatorio(models.Model):
    titulo = models.CharField(max_length=120)
    mensaje = models.TextField()
    fecha_aviso = models.DateField()