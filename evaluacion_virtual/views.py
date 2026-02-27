from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required

def index(request):
    """Página de inicio - redirige según autenticación"""
    if request.user.is_authenticated:
        # Redirigir según tipo de usuario
        if request.user.es_administrador():
            return redirect('dashboard_admin')
        else:
            return redirect('inicio_examen')
    
    return redirect('login')

@login_required(login_url='login')
def dashboard(request):
    """Dashboard central"""
    if request.user.es_administrador():
        return redirect('dashboard_admin')
    else:
        return redirect('inicio_examen')
