import os
import sys
import django

# Agregar el directorio del proyecto al path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# Configurar Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'evaluacion_virtual.settings')
django.setup()

from evaluaciones.models import TipoExamen, Categoria

def crear_tipos_examen():
    # Crear tipos de examen de ejemplo
    tipos = [
        {
            'nombre': 'Examen de Prueba General',
            'descripcion': 'Examen de evaluación general con preguntas de todas las categorías.',
            'instrucciones': 'Lee cada pregunta cuidadosamente y selecciona la respuesta correcta.',
            'num_preguntas': 10,
            'tiempo_limite': 3600,  # 60 minutos
            'puntaje_aprobacion': 60,
            'intentos_maximos': 3,
            'icono': 'fas fa-clipboard-list',
            'color': '#007bff',
        },
        {
            'nombre': 'Examen Técnico Avanzado',
            'descripcion': 'Examen técnico avanzado para candidatos con experiencia.',
            'instrucciones': 'Este examen evalúa conocimientos técnicos avanzados. Tómate tu tiempo para analizar cada pregunta.',
            'num_preguntas': 20,
            'tiempo_limite': 5400,  # 90 minutos
            'puntaje_aprobacion': 70,
            'intentos_maximos': 2,
            'icono': 'fas fa-code',
            'color': '#28a745',
        },
        {
            'nombre': 'Evaluación Rápida',
            'descripcion': 'Evaluación rápida de conocimientos básicos.',
            'instrucciones': 'Examen corto para evaluar conocimientos básicos. ¡Buena suerte!',
            'num_preguntas': 5,
            'tiempo_limite': 1800,  # 30 minutos
            'puntaje_aprobacion': 60,
            'intentos_maximos': 5,
            'icono': 'fas fa-bolt',
            'color': '#ffc107',
        },
    ]
    
    for tipo_data in tipos:
        tipo, created = TipoExamen.objects.get_or_create(
            nombre=tipo_data['nombre'],
            defaults=tipo_data
        )
        if created:
            print(f"[OK] Creado: {tipo.nombre}")
        else:
            print(f"[-] Ya existe: {tipo.nombre}")
    
    print("\nTipos de examen creados exitosamente!")

if __name__ == '__main__':
    crear_tipos_examen()
