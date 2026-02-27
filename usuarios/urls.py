from django.urls import path
from usuarios import views

urlpatterns = [
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('registro-candidato/', views.registro_candidato, name='registro_candidato'),
    path('perfil/', views.perfil_candidato, name='perfil_candidato'),
    path('dashboard/', views.dashboard_admin, name='dashboard_admin'),
]
