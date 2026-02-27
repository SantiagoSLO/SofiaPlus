from django.urls import path
from evaluaciones import views

urlpatterns = [
    # Gestión de preguntas (Admin)
    path('preguntas/', views.lista_preguntas, name='lista_preguntas'),
    path('preguntas/crear/', views.crear_pregunta, name='crear_pregunta'),
    path('preguntas/<int:pk>/editar/', views.editar_pregunta, name='editar_pregunta'),
    path('preguntas/<int:pk>/eliminar/', views.eliminar_pregunta, name='eliminar_pregunta'),
    path('preguntas/<int:pk>/toggle/', views.toggle_pregunta, name='toggle_pregunta'),
    
    # Examen (Candidato)
    path('inicio/', views.inicio_examen, name='inicio_examen'),
    path('iniciar/<int:tipo_examen_id>/', views.iniciar_examen, name='iniciar_examen'),
    path('guardar-respuesta/', views.guardar_respuesta, name='guardar_respuesta'),
    path('finalizar/', views.finalizar_examen, name='finalizar_examen'),
    path('resultado/', views.resultado_examen, name='resultado_examen'),
    path('resultado/<int:examen_id>/', views.resultado_examen, name='resultado_examen_id'),
    
    # Ranking (Admin)
    path('ranking/', views.ranking_candidatos, name='ranking'),
    path('enviar-correo/', views.enviar_correo, name='enviar_correo'),
]
