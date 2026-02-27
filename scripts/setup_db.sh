#!/bin/bash
# Script para configurar la base de datos

echo "====================================="
echo "Configurando Base de Datos"
echo "====================================="

# Crear base de datos MySQL
mysql -u root -p -e "CREATE DATABASE IF NOT EXISTS evaluacion_virtual_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;"

echo "✓ Base de datos creada"

# Aplicar migraciones
python manage.py migrate

echo "✓ Migraciones aplicadas"

# Crear datos de prueba
python scripts/seed_db.py

echo "====================================="
echo "✓ Setup completo"
echo "====================================="
