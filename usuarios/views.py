from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.views.generic import View, DetailView, UpdateView
from django.utils.decorators import method_decorator
from django.urls import reverse_lazy
from usuarios.forms import LoginForm, RegistroCandidatoForm, PerfilForm, UsuarioForm, CambiarPasswordForm
from usuarios.models import Usuario, Perfil
from usuarios.permissions import admin_required, candidato_required
from evaluaciones.utils import enviar_credenciales
import secrets


def login_view(request):
    """Vista de login único para todos los usuarios"""
    if request.user.is_authenticated:
        return redirect_segun_tipo_usuario(request.user)
    
    if request.method == 'POST':
        form = LoginForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            messages.success(request, f'Bienvenido, {user.get_full_name()}!')
            return redirect_segun_tipo_usuario(user)
        else:
            messages.error(request, 'Email o contraseña incorrectos.')
    else:
        form = LoginForm()
    
    return render(request, 'usuarios/login.html', {'form': form})


def redirect_segun_tipo_usuario(user):
    """Redirige al usuario según su tipo"""
    if user.tipo_usuario in ('admin', 'superuser'):
        return redirect('dashboard_admin')
    else:
        return redirect('inicio_examen')


def logout_view(request):
    """Vista para cerrar sesión"""
    logout(request)
    messages.success(request, 'Sesión cerrada correctamente.')
    return redirect('login')


@admin_required
def registro_candidato(request):
    """Vista para registrar candidatos (solo administradores)"""
    if request.method == 'POST':
        form = RegistroCandidatoForm(request.POST, request.FILES)
        if form.is_valid():
            usuario = form.save()
            # Generar contraseña temporal
            password = secrets.token_urlsafe(12)
            usuario.set_password(password)
            usuario.save()
            
            # Enviar credenciales por email
            if enviar_credenciales(usuario, password):
                messages.success(
                    request,
                    f'Candidato registrado correctamente. Credenciales enviadas a {usuario.email}'
                )
            else:
                messages.warning(
                    request,
                    f'Candidato registrado, pero hubo un error al enviar el email.'
                )
            
            return redirect('registro_candidato')
    else:
        form = RegistroCandidatoForm()
    
    return render(request, 'usuarios/registro_candidato.html', {'form': form})


@login_required(login_url='login')
def perfil_candidato(request):
    """Vista del perfil del candidato"""
    perfil = request.user.perfil
    
    if request.method == 'POST':
        # Determinar qué formulario se está enviando
        if 'cambiar_password' in request.POST:
            # Formulario de cambio de contraseña
            password_form = CambiarPasswordForm(request.user, request.POST)
            usuario_form = UsuarioForm(instance=request.user)
            perfil_form = PerfilForm(instance=perfil)
            
            if password_form.is_valid():
                password_form.save()
                messages.success(request, 'Contraseña actualizada correctamente.')
                return redirect('perfil_candidato')
        else:
            # Formulario de perfil
            usuario_form = UsuarioForm(request.POST, request.FILES, instance=request.user)
            perfil_form = PerfilForm(request.POST, instance=perfil)
            password_form = CambiarPasswordForm(request.user)
            
            if usuario_form.is_valid() and perfil_form.is_valid():
                usuario_form.save()
                perfil_form.save()
                messages.success(request, 'Perfil actualizado correctamente.')
                return redirect('perfil_candidato')
    else:
        usuario_form = UsuarioForm(instance=request.user)
        perfil_form = PerfilForm(instance=perfil)
        password_form = CambiarPasswordForm(request.user)
    
    contexto = {
        'usuario_form': usuario_form,
        'perfil_form': perfil_form,
        'password_form': password_form,
        'examen_completado': request.user.examen_completado,
        'puntaje_examen': request.user.puntaje_examen,
    }
    
    return render(request, 'usuarios/perfil_candidato.html', contexto)


@admin_required
def dashboard_admin(request):
    """Dashboard del administrador con estadísticas"""
    from evaluaciones.models import Examen
    from django.db.models import Count, Avg
    
    # Estadísticas
    total_candidatos = Usuario.objects.filter(tipo_usuario='candidato').count()
    examenes_completados = Examen.objects.filter(completado=True).count()
    promedio_puntajes = Examen.objects.filter(completado=True).aggregate(
        promedio=Avg('porcentaje')
    )['promedio'] or 0
    
    # Tasa de aprobación
    aprobados = Examen.objects.filter(aprobado=True, completado=True).count()
    tasa_aprobacion = (aprobados / examenes_completados * 100) if examenes_completados > 0 else 0
    
    contexto = {
        'total_candidatos': total_candidatos,
        'examenes_completados': examenes_completados,
        'promedio_puntajes': round(promedio_puntajes, 2),
        'tasa_aprobacion': round(tasa_aprobacion, 2),
    }
    
    return render(request, 'admin/dashboard.html', contexto)
