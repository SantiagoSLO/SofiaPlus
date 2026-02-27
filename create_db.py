import pymysql
import sys

# Laragon
configs = [
    {'host': '127.0.0.1', 'user': 'root', 'password': '1234'},
    {'host': 'localhost', 'user': 'root', 'password': '1234'},
    {'host': '127.0.0.1', 'user': 'root', 'password': ''},
]

connection = None
for config in configs:
    try:
        print(f"Intentando conectar con {config}...")
        connection = pymysql.connect(
            **config,
            charset='utf8mb4',
            cursorclass=pymysql.cursors.DictCursor
        )
        print("✓ Conexión exitosa")
        break
    except pymysql.Error as e:
        continue

if connection is None:
    print("✗ No se pudo conectar a MySQL. ¿Está corriendo Laragon?")
    sys.exit(1)

try:
    with connection:
        with connection.cursor() as cursor:
            cursor.execute("""
                CREATE DATABASE IF NOT EXISTS evaluacion_virtual_db 
                CHARACTER SET utf8mb4 
                COLLATE utf8mb4_unicode_ci;
            """)
            print("✓ Base de datos 'evaluacion_virtual_db' creada exitosamente")
            connection.commit()
            
except pymysql.Error as e:
    print(f"✗ Error de MySQL: {e}")
    sys.exit(1)
except Exception as e:
    print(f"✗ Error: {e}")
    sys.exit(1)
