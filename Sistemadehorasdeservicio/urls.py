from django.contrib import admin
from django.urls import include, path
from principal import views


urlpatterns = [
    path('admin/', admin.site.urls),

    path('', views.inicio, name='inicio'),
    path('inicio/', views.inicio),
    path('contacto/', views.contacto, name='contacto'),

    path('registro/', views.registro_usuario, name='registro_usuario'),

    path('dashboard/', views.dashboard_redirect, name='dashboard_redirect'),

    path('admin-panel/', views.vista_administrador, name='vista_administrador'),
    path('estudiante-panel/', views.vista_estudiante, name='vista_estudiante'),

    path(
        'cambiar-estado/<int:pk>/<str:accion>/',
        views.cambiar_estado_horas,
        name='cambiar_estado_horas'
    ),

    path(
        'admin-panel/liberar/<int:pk>/',
        views.liberar_expediente,
        name='liberar_expediente'
    ),

    path(
        'estudiante-panel/constancia/',
        views.descargar_constancia,
        name='descargar_constancia'
    ),

    path(
        'modulos-interactivos/',
        views.modulos_interactivos,
        name='modulos_interactivos'
    ),

    path('accounts/', include('django.contrib.auth.urls')),
]