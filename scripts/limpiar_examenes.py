"""
Script para limpiar exámenes duplicados y corregir estados.
"""
import os
import sys
import django
import io

# Configurar salida UTF-8 para Windows
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

# Agregar el directorio padre al path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'evaluacion_virtual.settings')
django.setup()

from evaluaciones.models import Examen
from usuarios.models import Usuario


def limpiar_examenes_duplicados():
    """Elimina exámenes duplicados y corrige estados"""
    print("=" * 60)
    print("LIMPIEZA DE EXÁMENES DUPLICADOS")
    print("=" * 60)
    
    # Obtener todos los candidatos
    candidatos = Usuario.objects.filter(tipo_usuario='candidato')
    
    for candidato in candidatos:
        # Obtener exámenes en progreso
        examenes_en_progreso = Examen.objects.filter(
            candidato=candidato,
            completado=False,
            estado='en_progreso'
        ).order_by('-fecha_inicio')
        
        if examenes_en_progreso.count() > 1:
            print(f"\nCandidato: {candidato.get_full_name()}")
            print(f"  Exámenes en progreso encontrados: {examenes_en_progreso.count()}")
            
            # Mantener solo el más reciente
            examen_a_mantener = examenes_en_progreso.first()
            examenes_a_eliminar = examenes_en_progreso[1:]
            
            for examen in examenes_a_eliminar:
                print(f"  - Eliminando examen {examen.id} ({examen.tipo_examen})")
                examen.delete()
            
            print(f"  ✓ Mantenido examen {examen_a_mantener.id}")
    
    # Marcar exámenes sin fecha_inicio como pendientes
    examenes_sin_inicio = Examen.objects.filter(
        fecha_inicio__isnull=True,
        estado='en_progreso'
    )
    
    for examen in examenes_sin_inicio:
        examen.estado = 'pendiente'
        examen.save()
        print(f"Examen {examen.id} marcado como pendiente")
    
    print("\n" + "=" * 60)
    print("RESUMEN")
    print("=" * 60)
    print(f"Total de exámenes: {Examen.objects.count()}")
    print(f"Exámenes completados: {Examen.objects.filter(completado=True).count()}")
    print(f"Exámenes en progreso: {Examen.objects.filter(estado='en_progreso', completado=False).count()}")
    print(f"Exámenes pendientes: {Examen.objects.filter(estado='pendiente', completado=False).count()}")
    print("=" * 60)
    print("✓ Limpieza completada")


if __name__ == '__main__':
    limpiar_examenes_duplicados()
