# Guía de Instalación y Configuración

## Sistema de Evaluación Técnica Virtual

### Requisitos Previos

- Python 3.8 o superior
- MySQL 5.7 o superior
- pip (gestor de paquetes Python)
- Git (opcional)

### Paso 1: Preparar el Ambiente

1. **Crear entorno virtual**
```bash
cd c:\laragon\www\SofiaPlus
python -m venv venv
venv\Scripts\activate
```

2. **Instalar dependencias**
```bash
pip install -r requirements.txt
```

### Paso 2: Configurar la Base de Datos

1. **Crear base de datos MySQL**
```bash
# Abrir MySQL y ejecutar:
CREATE DATABASE evaluacion_virtual_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
```

Alternativa desde línea de comandos:
```bash
mysql -u root -e "CREATE DATABASE evaluacion_virtual_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;"
```

2. **Crear archivo .env**
```bash
copy .env.example .env
```

3. **Editar .env con tus configuraciones:**
```env
DEBUG=True
SECRET_KEY=your-secret-key-here
DB_NAME=evaluacion_virtual_db
DB_USER=root
DB_PASSWORD=
DB_HOST=127.0.0.1
DB_PORT=3306
```

### Paso 3: Aplicar Migraciones

```bash
python manage.py migrate
```

### Paso 4: Crear Datos de Prueba (Opcional)

```bash
python scripts/seed_db.py
```

Esto creará:
- 1 Superusuario: `admin` / `admin123`
- 1 Administrador: `admin@empresa.com` / `admin123`
- 2 Candidatos de prueba
- Categorías y preguntas de ejemplo

### Paso 5: Ejecutar el Servidor

```bash
python manage.py runserver
```

Acceder a: `http://localhost:8000`

## Configuración de Email (Opcional)

Para envío automático de credenciales:

1. **Habilitar en Gmail:**
   - Ir a: https://myaccount.google.com/apppasswords
   - Crear contraseña de aplicación

2. **Configurar en .env:**
```env
EMAIL_BACKEND=django.core.mail.backends.smtp.EmailBackend
EMAIL_HOST=smtp.gmail.com
EMAIL_PORT=587
EMAIL_USE_TLS=True
EMAIL_HOST_USER=tu-email@gmail.com
EMAIL_HOST_PASSWORD=tu-contraseña-app
```

3. **Por defecto (desarrollo):**
- Los emails se mostran en la consola
- Cambiar: `EMAIL_BACKEND=django.core.mail.backends.console.EmailBackend`

## Estructura de Directorios Creados

```
c:\laragon\www\SofiaPlus\
├── evaluacion_virtual/          # Configuración principal
├── usuarios/                    # App de autenticación
├── evaluaciones/                # App de exámenes
├── templates/                   # Templates HTML
│   ├── base.html
│   ├── usuarios/
│   ├── evaluaciones/
│   ├── admin/
│   ├── partials/
│   └── emails/
├── static/                      # CSS, JavaScript, imágenes
│   ├── css/
│   │   ├── styles.css
│   │   └── examen.css
│   ├── js/
│   │   ├── main.js
│   │   └── examen.js
│   └── img/
├── media/                       # Fotos de perfil subidas
├── scripts/                     # Scripts de utilidad
│   ├── seed_db.py
│   └── setup_db.sh
├── requirements.txt             # Dependencias
├── requirements-dev.txt         # Dependencias desarrollo
├── manage.py
├── README.md
└── .env                        # Variables de entorno
```

## Credenciales de Prueba

Después de ejecutar `seed_db.py`:

| Tipo | Email | Contraseña |
|------|-------|-----------|
| Superusuario | admin | admin123 |
| Administrador | admin@empresa.com | admin123 |
| Candidato 1 | candidato1@example.com | candidato123 |
| Candidato 2 | candidato2@example.com | candidato123 |

## Primeros Pasos

### Para Administrador:

1. Iniciar sesión con `admin@empresa.com`
2. Ir a Dashboard
3. Crear categorías de preguntas
4. Agregar preguntas al banco
5. Registrar candidatos
6. Ver ranking

### Para Candidato:

1. Iniciar sesión con sus credenciales
2. Completar perfil (opcional)
3. Hacer examen (1 única vez)
4. Ver resultados

### Para Superusuario:

1. Iniciar sesión: `http://localhost:8000/admin/`
2. Usuario: `admin`
3. Contraseña: `admin123`
4. Acceso completo a todos los modelos

## Problemas Comunes

### Error: ModuleNotFoundError
- Asegurarse que el entorno virtual esté activado
- Ejecutar: `pip install -r requirements.txt`

### Error: No database
- Crear la base de datos MySQL
- Ejecutar migraciones: `python manage.py migrate`

### Error: Static files not found
- Ejecutar: `python manage.py collectstatic`

### Puerto 8000 ya en uso
- Cambiar puerto: `python manage.py runserver 8001`

## Seguridad en Producción

⚠️ **Antes de desplegar a producción:**

1. Cambiar `SECRET_KEY` en .env
2. Cambiar `DEBUG=False`
3. Configurar `ALLOWED_HOSTS`
4. Usar HTTPS
5. Configurar email SMTP real
6. Usar base de datos MySQL externa
7. Ejecutar verificaciones de seguridad:

```bash
python manage.py check --deploy
```

## Testing

Ejecutar pruebas:
```bash
pytest
pytest --cov  # Con cobertura
```

## Despliegue en Producción

Ver archivo `docs/despliegue.md` para instrucciones completas.

## Soporte

Para soporte técnico, contactar con el equipo de desarrollo.
