from django.contrib.auth.models import User
from django.db import models


class HorasServicio(models.Model):
  ESTADOS = [
      ('Pendiente', 'Pendiente'),
      ('Aprobado', 'Aprobado'),
      ('Rechazado', 'Rechazado'),
  ]

  estudiante = models.ForeignKey(
      User, on_delete=models.CASCADE, related_name='horas_estudiante'
  )
  actividad = models.TextField()
  horas_realizadas = models.DecimalField(max_digits=5, decimal_places=2)
  fecha = models.DateField()
  estado = models.CharField(max_length=20, choices=ESTADOS, default='Pendiente')
  comentario_admin = models.TextField(blank=True, null=True)

  def __str__(self):
    return (
        f'{self.estudiante.username} - {self.horas_realizadas} hrs ('
        f'{self.estado})'
    )