import os
import sys
import django

# Agregar el directorio del proyecto al path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# Configurar Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'evaluacion_virtual.settings')
django.setup()

from django.db import connection

def check_and_add_column():
    with connection.cursor() as cursor:
        # Verificar si la columna tipo_examen_id existe
        cursor.execute("SHOW COLUMNS FROM evaluaciones_examen LIKE 'tipo_examen_id'")
        result = cursor.fetchone()
        
        if result is None:
            print("Agregando columna tipo_examen_id...")
            # Primero agregar la columna sin FK
            cursor.execute("""
                ALTER TABLE evaluaciones_examen 
                ADD COLUMN tipo_examen_id BIGINT NULL
            """)
            # Luego agregar la FK
            cursor.execute("""
                ALTER TABLE evaluaciones_examen 
                ADD CONSTRAINT evaluaciones_examen_tipo_examen_id_fk 
                FOREIGN KEY (tipo_examen_id) REFERENCES evaluaciones_tipoexamen(id)
            """)
            print("Columna agregada exitosamente")
        else:
            print("La columna tipo_examen_id ya existe")
        
        # Verificar si el índice existe
        cursor.execute("SHOW INDEX FROM evaluaciones_examen WHERE Key_name = 'evaluacione_candida_48d866_idx'")
        index_result = cursor.fetchone()
        
        if index_result is None:
            print("Agregando índice...")
            cursor.execute("""
                CREATE INDEX evaluacione_candida_48d866_idx 
                ON evaluaciones_examen (candidato_id, tipo_examen_id)
            """)
            print("Índice agregado exitosamente")
        else:
            print("El índice ya existe")

if __name__ == '__main__':
    check_and_add_column()
