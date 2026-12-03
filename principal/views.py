from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from .forms import HorasEstudianteForm
from .models import HorasServicio


def inicio(request):
  return render(request, 'inicio.html')


def contacto(request):
  return render(request, 'contacto.html')


@login_required
def dashboard_redirect(request):
  # Verificamos si el usuario pertenece al grupo 'Administrador' o 'Estudiante'
  if request.user.groups.filter(name='Administrador').exists():
    return redirect('vista_administrador')
  elif request.user.groups.filter(name='Estudiante').exists():
    return redirect('vista_estudiante')
  else:
    return render(request, 'inicio.html')


@login_required
def vista_administrador(request):
  if not request.user.groups.filter(name='Administrador').exists():
    return redirect('dashboard_redirect')

  # Obtener los reportes pendientes de los alumnos (HU02)
  reportes_pendientes = HorasServicio.objects.filter(estado='Pendiente')
  return render(
      request,
      'administrador.html',
      {'reportes_pendientes': reportes_pendientes},
  )


@login_required
def vista_estudiante(request):
  if not request.user.groups.filter(name='Estudiante').exists():
    return redirect('dashboard_redirect')

  # Manejo del formulario de registro de horas (HU01) y listado personal
  mis_horas = HorasServicio.objects.filter(estudiante=request.user)

  if request.method == 'POST':
    form = HorasEstudianteForm(request.POST)
    if form.is_valid():
      registro = form.save(commit=False)
      registro.estudiante = request.user
      registro.estado = 'Pendiente'
      registro.save()
      return redirect('vista_estudiante')
  else:
    form = HorasEstudianteForm()

  return render(
      request, 'estudiante.html', {'form': form, 'mis_horas': mis_horas}
  )


@login_required
def cambiar_estado_horas(request, pk, accion):
  if not request.user.groups.filter(name='Administrador').exists():
    return redirect('dashboard_redirect')

  registro = get_object_or_404(HorasServicio, pk=pk)

  if accion == 'aprobar':
    registro.estado = 'Aprobado'
  elif accion == 'rechazar':
    registro.estado = 'Rechazado'

  registro.save()
  return redirect('vista_administrador')