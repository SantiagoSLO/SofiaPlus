from django.contrib.auth.mixins import LoginRequiredMixin
from django.core.exceptions import PermissionDenied


class AdminRequiredMixin(LoginRequiredMixin):
    """Mixin que requiere que el usuario sea administrador"""
    def dispatch(self, request, *args, **kwargs):
        if not request.user.es_administrador():
            raise PermissionDenied("No tienes permiso para acceder a esta página.")
        return super().dispatch(request, *args, **kwargs)


class CandidatoRequiredMixin(LoginRequiredMixin):
    """Mixin que requiere que el usuario sea candidato"""
    def dispatch(self, request, *args, **kwargs):
        if not request.user.es_candidato():
            raise PermissionDenied("Solo los candidatos pueden acceder a esta página.")
        return super().dispatch(request, *args, **kwargs)


class ExamenDisponibleMixin(CandidatoRequiredMixin):
    """Mixin que verifica si el candidato puede hacer el examen"""
    def dispatch(self, request, *args, **kwargs):
        if request.user.examen_completado:
            raise PermissionDenied("Ya has completado el examen.")
        return super().dispatch(request, *args, **kwargs)
