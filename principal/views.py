from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from .forms import HorasEstudianteForm
from .models import (
    HorasServicio, InscripcionDigital, RegistroAsistencia, 
    ComentarioRetroalimentacion, Recordatorio
)


def inicio(request):
  recordatorios = Recordatorio.objects.all().order_by('fecha_aviso')
  return render(request, 'inicio.html', {'recordatorios': recordatorios})


def contacto(request):
  if request.method == 'POST' and request.user.is_authenticated:
    mensaje = request.POST.get('mensaje')
    if mensaje:
      ComentarioRetroalimentacion.objects.create(
          usuario=request.user,
          mensaje=mensaje
      )
    return redirect('contacto')

  comentarios = ComentarioRetroalimentacion.objects.all().order_by('-id')
  return render(request, 'contacto.html', {'comentarios': comentarios})


@login_required
def dashboard_redirect(request):
  # Si es superusuario o admin, va al panel de administrador
  if request.user.is_superuser or request.user.username == 'admin' or request.user.groups.filter(
      name='Administrador'
  ).exists():
    return redirect('vista_administrador')
  else:
    # Todos los demás usuarios (incluyendo alumnos nuevos sin grupo) van a estudiante
    return redirect('vista_estudiante')


@login_required
def vista_administrador(request):
  if not (request.user.is_superuser or request.user.groups.filter(name='Administrador').exists()):
    return redirect('dashboard_redirect')

  reportes_pendientes = HorasServicio.objects.filter(estado='Pendiente')
  todos_expedientes = HorasServicio.objects.all()
  return render(
      request,
      'administrador.html',
      {
          'reportes_pendientes': reportes_pendientes,
          'todos_expedientes': todos_expedientes,
      },
  )


@login_required
def vista_estudiante(request):
  # Quitamos el bloqueo estricto de grupo para evitar ciclos si el alumno aún no fue asignado a un grupo
  mis_horas = HorasServicio.objects.filter(estudiante=request.user)
  total_horas_aprobadas = sum(h.horas_realizadas for h in mis_horas if h.estado == 'Aprobado')
  puede_descargar = total_horas_aprobadas >= 480

  if request.method == 'POST':
    tipo_accion = request.POST.get('tipo_accion', 'horas')
    
    if tipo_accion == 'inscripcion':
      InscripcionDigital.objects.create(
          estudiante=request.user,
          matricula=request.POST.get('matricula'),
          carrera=request.POST.get('carrera'),
          area_asignada=request.POST.get('area_asignada')
      )
      return redirect('vista_estudiante')
      
    elif tipo_accion == 'asistencia':
      RegistroAsistencia.objects.create(
          estudiante=request.user,
          hora_entrada=request.POST.get('hora_entrada'),
          hora_salida=request.POST.get('hora_salida')
      )
      return redirect('vista_estudiante')
      
    else:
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
      request,
      'estudiante.html',
      {
          'form': form,
          'mis_horas': mis_horas,
          'total_horas_aprobadas': total_horas_aprobadas,
          'puede_descargar': puede_descargar,
      },
  )


@login_required
def cambiar_estado_horas(request, pk, accion):
  if not (request.user.is_superuser or request.user.groups.filter(name='Administrador').exists()):
    return redirect('dashboard_redirect')

  registro = get_object_or_404(HorasServicio, pk=pk)

  if accion == 'aprobar':
    registro.estado = 'Aprobado'
  elif accion == 'rechazar':
    registro.estado = 'Rechazado'

  registro.save()
  return redirect('vista_administrador')


@login_required
def liberar_expediente(request, pk):
  if not (request.user.is_superuser or request.user.groups.filter(name='Administrador').exists()):
    return redirect('dashboard_redirect')
  
  expediente = get_object_or_404(HorasServicio, pk=pk)
  expediente.estado = 'Liberado'
  expediente.save()
  return redirect('vista_administrador')


@login_required
def descargar_constancia(request):
  expediente = HorasServicio.objects.filter(estudiante=request.user)
  return render(request, 'constancia_pdf.html', {'expediente': expediente})


@login_required
def modulos_interactivos(request):
  if request.method == 'POST':
    tipo = request.POST.get('tipo_formulario')
    if tipo == 'inscripcion':
      InscripcionDigital.objects.create(
          estudiante=request.user,
          matricula=request.POST.get('matricula'),
          carrera=request.POST.get('carrera'),
          area_asignada=request.POST.get('area_asignada')
      )
    elif tipo == 'asistencia':
      RegistroAsistencia.objects.create(
          estudiante=request.user,
          hora_entrada=request.POST.get('hora_entrada'),
          hora_salida=request.POST.get('hora_salida')
      )
    elif tipo == 'comentario':
      ComentarioRetroalimentacion.objects.create(
          usuario=request.user,
          mensaje=request.POST.get('mensaje')
      )
    elif tipo == 'recordatorio':
      Recordatorio.objects.create(
          titulo=request.POST.get('titulo'),
          mensaje=request.POST.get('mensaje_recordatorio'),
          fecha_aviso=request.POST.get('fecha_aviso')
      )
    return redirect('modulos_interactivos')

  contexto = {
      'inscripciones': InscripcionDigital.objects.filter(estudiante=request.user),
      'asistencias': RegistroAsistencia.objects.filter(estudiante=request.user),
      'comentarios': ComentarioRetroalimentacion.objects.all().order_by('-id'),
      'recordatorios': Recordatorio.objects.all().order_by('fecha_aviso'),
  }
  return render(request, 'modulos_interactivos.html', contexto)