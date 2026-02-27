import os
import sys
import django

# Agregar el directorio padre al path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'evaluacion_virtual.settings')
django.setup()

from usuarios.models import Usuario, Perfil
from evaluaciones.models import Categoria, Pregunta, OpcionRespuesta

# Crear categorías de prueba
def crear_categorias():
    categorias = [
        {'nombre': 'Python', 'descripcion': 'Preguntas sobre Python', 'icono': 'fab fa-python', 'color': '#3776ab'},
        {'nombre': 'JavaScript', 'descripcion': 'Preguntas sobre JavaScript', 'icono': 'fab fa-js', 'color': '#f7df1e'},
        {'nombre': 'SQL', 'descripcion': 'Preguntas sobre SQL', 'icono': 'fas fa-database', 'color': '#336791'},
        {'nombre': 'HTML/CSS', 'descripcion': 'Preguntas sobre HTML y CSS', 'icono': 'fab fa-html5', 'color': '#e34c26'},
    ]
    
    for cat_data in categorias:
        categoria, created = Categoria.objects.get_or_create(
            nombre=cat_data['nombre'],
            defaults={
                'descripcion': cat_data['descripcion'],
                'icono': cat_data['icono'],
                'color': cat_data['color']
            }
        )
        if created:
            print(f"✓ Categoría creada: {categoria.nombre}")

def crear_preguntas():
    """Crear preguntas de prueba"""
    categoria_python = Categoria.objects.get_or_create(nombre='Python')[0]
    
    preguntas_datos = [
        {
            'texto': '¿Cuál es la función correcta para imprimir en Python?',
            'opciones': [
                {'texto': 'print()', 'correcta': True},
                {'texto': 'echo()', 'correcta': False},
                {'texto': 'display()', 'correcta': False},
            ],
            'explicacion': 'print() es la función correcta en Python para imprimir en consola.'
        },
        {
            'texto': '¿Cuál es la forma correcta de crear una lista en Python?',
            'opciones': [
                {'texto': 'lista = []', 'correcta': True},
                {'texto': 'lista = ()', 'correcta': False},
                {'texto': 'lista = {}', 'correcta': False},
            ],
            'explicacion': 'En Python, las listas se crean usando corchetes [].'
        }
    ]
    
    for pregunta_data in preguntas_datos:
        pregunta, created = Pregunta.objects.get_or_create(
            texto=pregunta_data['texto'],
            defaults={
                'categoria': categoria_python,
                'explicacion': pregunta_data['explicacion'],
                'dificultad': 'facil'
            }
        )
        
        if created:
            for i, opcion_data in enumerate(pregunta_data['opciones']):
                OpcionRespuesta.objects.create(
                    pregunta=pregunta,
                    texto=opcion_data['texto'],
                    es_correcta=opcion_data['correcta'],
                    orden=i
                )
            print(f"✓ Pregunta creada: {pregunta.texto[:50]}...")

def crear_superusuario():
    """Crear superusuario de prueba"""
    if not Usuario.objects.filter(username='admin').exists():
        usuario = Usuario.objects.create_superuser(
            username='admin',
            email='admin@example.com',
            password='admin123',
            cedula='12345678',
            tipo_usuario='superuser'
        )
        print(f"✓ Superusuario creado: {usuario.username}")
    else:
        print("✓ Superusuario ya existe")

def crear_administrador():
    """Crear administrador de prueba"""
    if not Usuario.objects.filter(username='admin@empresa.com').exists():
        usuario = Usuario.objects.create_user(
            username='admin@empresa.com',
            email='admin@empresa.com',
            password='admin123',
            first_name='Juan',
            last_name='Administrador',
            cedula='87654321',
            tipo_usuario='admin'
        )
        print(f"✓ Administrador creado: {usuario.get_full_name()}")
    else:
        print("✓ Administrador ya existe")

def crear_candidatos():
    """Crear candidatos de prueba"""
    candidatos = [
        {
            'username': 'candidato1@example.com',
            'email': 'candidato1@example.com',
            'password': 'candidato123',
            'first_name': 'Carlos',
            'last_name': 'González',
            'cedula': '11111111'
        },
        {
            'username': 'candidato2@example.com',
            'email': 'candidato2@example.com',
            'password': 'candidato123',
            'first_name': 'María',
            'last_name': 'López',
            'cedula': '22222222'
        }
    ]
    
    for cand_data in candidatos:
        if not Usuario.objects.filter(username=cand_data['username']).exists():
            usuario = Usuario.objects.create_user(
                **cand_data,
                tipo_usuario='candidato'
            )
            print(f"✓ Candidato creado: {usuario.get_full_name()}")

if __name__ == '__main__':
    print("=" * 50)
    print("Creando datos de prueba...")
    print("=" * 50)
    
    crear_categorias()
    crear_preguntas()
    crear_superusuario()
    crear_administrador()
    crear_candidatos()
    
    print("=" * 50)
    print("✓ Datos de prueba creados correctamente")
    print("=" * 50)
    print("\nCredenciales de prueba:")
    print("Superusuario: admin / admin123")
    print("Administrador: admin@empresa.com / admin123")
    print("Candidato 1: candidato1@example.com / candidato123")
    print("Candidato 2: candidato2@example.com / candidato123")
