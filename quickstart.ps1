#!/bin/bash
# Quick Start Script for Windows (PowerShell)

Write-Host "============================================" -ForegroundColor Cyan
Write-Host "Sistema de Evaluación Técnica Virtual" -ForegroundColor Cyan
Write-Host "Quick Start Guide" -ForegroundColor Cyan
Write-Host "============================================" -ForegroundColor Cyan

Write-Host "`n[1/5] Creando entorno virtual..." -ForegroundColor Yellow
python -m venv venv
. .\venv\Scripts\Activate.ps1

Write-Host "`n[2/5] Instalando dependencias..." -ForegroundColor Yellow
pip install -r requirements.txt

Write-Host "`n[3/5] Creando base de datos..." -ForegroundColor Yellow
Write-Host "Nota: Asegúrate que MySQL esté ejecutándose. Si es necesario, ejecuta manualmente:"
Write-Host "mysql -u root -e 'CREATE DATABASE evaluacion_virtual_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;'"

Write-Host "`n[4/5] Aplicando migraciones..." -ForegroundColor Yellow
python manage.py migrate

Write-Host "`n[5/5] Creando datos de prueba..." -ForegroundColor Yellow
python scripts/seed_db.py

Write-Host "`n============================================" -ForegroundColor Green
Write-Host "✓ Instalación completada" -ForegroundColor Green
Write-Host "============================================" -ForegroundColor Green

Write-Host "`nPara iniciar el servidor:" -ForegroundColor Cyan
Write-Host "python manage.py runserver"

Write-Host "`nAccede a:" -ForegroundColor Cyan
Write-Host "http://localhost:8000 (Aplicación)"
Write-Host "http://localhost:8000/admin/ (Admin Django)"

Write-Host "`nCredenciales de prueba:" -ForegroundColor Cyan
Write-Host "Superusuario: admin / admin123"
Write-Host "Administrador: admin@empresa.com / admin123"
Write-Host "Candidato: candidato1@example.com / candidato123"
