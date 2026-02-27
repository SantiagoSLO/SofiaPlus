"""
Django settings for evaluacion_virtual project.
"""

from pathlib import Path
import os
from decouple import config

# Build paths inside the project like this: BASE_DIR / 'subdir'.
BASE_DIR = Path(__file__).resolve().parent.parent

# SECURITY WARNING: keep the secret key used in production secret!
SECRET_KEY = config('SECRET_KEY', default='django-insecure-your-secret-key-change-in-production')

# SECURITY WARNING: don't run with debug turned on in production!
# Lee del archivo .env directamente, ignorando variable de entorno del sistema
import os
DEBUG = os.environ.get('DEBUG', 'True') == 'True'

ALLOWED_HOSTS = config('ALLOWED_HOSTS', default='localhost,127.0.0.1').split(',')

# Application definition
INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    
    # Third party apps
    'crispy_forms',
    'crispy_bootstrap5',
    
    # Local apps
    'usuarios.apps.UsuariosConfig',
    'evaluaciones.apps.EvaluacionesConfig',
]

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

ROOT_URLCONF = 'evaluacion_virtual.urls'

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [BASE_DIR / 'templates'],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.debug',
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]

WSGI_APPLICATION = 'evaluacion_virtual.wsgi.application'

# Database
DATABASES = {
    'default': {
        'ENGINE': config('DB_ENGINE', default='django.db.backends.mysql'),
        'NAME': config('DB_NAME', default='evaluacion_virtual_db'),
        'USER': config('DB_USER', default='root'),
        'PASSWORD': config('DB_PASSWORD', default=''),
        'HOST': config('DB_HOST', default='127.0.0.1'),
        'PORT': config('DB_PORT', default='3306'),
        'OPTIONS': {
            'charset': 'utf8mb4',
        },
    }
}

# Password validation
AUTH_PASSWORD_VALIDATORS = [
    {
        'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator',
    },
]

# Internationalization
LANGUAGE_CODE = 'es-es'
TIME_ZONE = 'America/Bogota'
USE_I18N = True
USE_TZ = True

# Static files (CSS, JavaScript, Images)
STATIC_URL = '/static/'
STATIC_ROOT = BASE_DIR / 'staticfiles'
STATICFILES_DIRS = [BASE_DIR / 'static']

# Media files
MEDIA_URL = '/media/'
MEDIA_ROOT = BASE_DIR / 'media'

# Default primary key field type
DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'

# Custom User Model
AUTH_USER_MODEL = 'usuarios.Usuario'

# Crispy Forms Settings
CRISPY_ALLOWED_TEMPLATE_PACKS = "bootstrap5"
CRISPY_TEMPLATE_PACK = "bootstrap5"

# Email Configuration
#estas son las credenciales de gmail para poder enviar correos
#variables de entorno para no exponer las credenciales en el código
# el EMAIL_BACKEND es el que se usa para enviar correos desde django, 
# en este caso se usa el backend de smtp de django, que es el que se usa para enviar correos desde gmail
EMAIL_BACKEND = 'django.core.mail.backends.smtp.EmailBackend'
# el EMAIL_HOST es el servidor de correo que se usa para enviar correos desde django 
#cambiar el valor de email_host para que se use el correo de gmail o usar otro 
# correo para enviar los correos desde django
EMAIL_HOST = 'smtp.gmail.com'

# el EMAIL_PORT es el puerto de conexión al servidor de
# correo que se usa para enviar correos desde django
EMAIL_PORT = 587
# el EMAIL_USE_TLS es una variable booleana que indica si se debe usar TLS 
# (Transport Layer Security) para la conexión al servidor de correo
EMAIL_USE_TLS = True    
# el EMAIL_HOST_USER es el usuario de correo que se usa para enviar correos desde django
#eso quiere decir que se usa un correo de gmail, y el usuario es el mismo que se usa para
#acceder a la cuenta de gmail
EMAIL_HOST_USER = 'santiagoloaizaospina234@gmail.com'
#el EMAIL_HOST_PASSWORD es la contraseña se recomienda no usar la contraseña original si no una 
# app password de gmail clave unica y especifica sin usar la contraseña original de la cuenta de gmail
# para evitar problemas de seguridad al enviar correos desde django
#por medio de este enlace se puede generar una app password de gmail clave unica
#https://myaccount.google.com/apppasswords
EMAIL_HOST_PASSWORD = 'plit bmyg ocfw bdea'
#DEFAULT_FROM_EMAIL es el email de la cuenta de gmail que se usa para enviar los correos 
# desde django y es importante que sea la misma que se usa en el correo de gmail 
# para evitar problemas de autenticación al enviar correos desde django
DEFAULT_FROM_EMAIL = 'santiagoloaizaospina234@gmail.com'

# Session Configuration
SESSION_COOKIE_AGE = 3600  # 60 minutes
SESSION_EXPIRE_AT_BROWSER_CLOSE = True
SESSION_COOKIE_SECURE = False  # Set to True in production
SESSION_COOKIE_HTTPONLY = True

# Security Settings
SECURE_BROWSER_XSS_FILTER = True
SECURE_CONTENT_SECURITY_POLICY = {
    "default-src": ("'self'",),
    "script-src": ("'self'", "'unsafe-inline'", "cdn.jsdelivr.net", "cdn.tailwindcss.com"),
    "style-src": ("'self'", "'unsafe-inline'", "cdn.jsdelivr.net"),
}
X_FRAME_OPTIONS = 'DENY'

# Logging
LOGGING = {
    'version': 1,
    'disable_existing_loggers': False,
    'handlers': {
        'file': {
            'level': 'INFO',
            'class': 'logging.FileHandler',
            'filename': BASE_DIR / 'logs' / 'debug.log',
        },
    },
    'loggers': {
        'django': {
            'handlers': ['file'],
            'level': 'INFO',
            'propagate': True,
        },
    },
}

# Ensure logs directory exists
LOGS_DIR = BASE_DIR / 'logs'
LOGS_DIR.mkdir(exist_ok=True)
