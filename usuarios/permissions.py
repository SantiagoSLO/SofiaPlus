from django.contrib.auth.decorators import login_required
from django.core.exceptions import PermissionDenied
from functools import wraps
from django.shortcuts import redirect


def admin_required(view_func):
    """Decorador que requiere que el usuario sea administrador"""
    @wraps(view_func)
    @login_required(login_url='login')
    def wrapped_view(request, *args, **kwargs):
        if not request.user.es_administrador():
            raise PermissionDenied("No tienes permiso para acceder a esta página.")
        return view_func(request, *args, **kwargs)
    return wrapped_view


def candidato_required(view_func):
    """Decorador que requiere que el usuario sea candidato"""
    @wraps(view_func)
    @login_required(login_url='login')
    def wrapped_view(request, *args, **kwargs):
        if not request.user.es_candidato():
            raise PermissionDenied("Solo los candidatos pueden acceder a esta página.")
        return view_func(request, *args, **kwargs)
    return wrapped_view


def examen_disponible(view_func):
    """Decorador que verifica si el candidato puede hacer el examen"""
    @wraps(view_func)
    @login_required(login_url='login')
    def wrapped_view(request, *args, **kwargs):
        if not request.user.puede_hacer_examen():
            raise PermissionDenied("No tienes permiso para hacer el examen.")
        return view_func(request, *args, **kwargs)
    return wrapped_view


class AdminRequiredMixin:
    """Mixin que requiere que el usuario sea administrador"""
    def dispatch(self, request, *args, **kwargs):
        if not request.user.is_authenticated or not request.user.es_administrador():
            raise PermissionDenied("No tienes permiso para acceder a esta página.")
        return super().dispatch(request, *args, **kwargs)


class CandidatoRequiredMixin:
    """Mixin que requiere que el usuario sea candidato"""
    def dispatch(self, request, *args, **kwargs):
        if not request.user.is_authenticated or not request.user.es_candidato():
            raise PermissionDenied("Solo los candidatos pueden acceder a esta página.")
        return super().dispatch(request, *args, **kwargs)


class LoginRequiredMixin:
    """Mixin que requiere que el usuario esté autenticado"""
    def dispatch(self, request, *args, **kwargs):
        if not request.user.is_authenticated:
            return redirect('login')
        return super().dispatch(request, *args, **kwargs)
