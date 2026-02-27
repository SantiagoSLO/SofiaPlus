# Sistema de Evaluación Técnica Virtual

## Descripción

Sistema web robusto para la gestión centralizada de evaluaciones técnicas en procesos de selección de candidatos.

## Características Principales

- ✅ Autenticación segura con tres tipos de usuarios (Superusuario, Administrador, Candidato)
- ✅ Banco de preguntas organizado por categorías
- ✅ Examen automatizado con 10 preguntas aleatorias
- ✅ Timer con límite de 60 minutos
- ✅ Control de 1 único intento por candidato
- ✅ Envío automático de credenciales por email
- ✅ Ranking con estadísticas en tiempo real
- ✅ Diseño responsivo para móviles y desktop
- ✅ Panel administrativo con múltiples funcionalidades

## Requisitos

- Python 3.8+
- Django 4.2+
- MySQL 5.7+
- pip (gestor de paquetes Python)

## Instalación

### 1. Clonar o descargar el proyecto

```bash
cd c:\laragon\www\SofiaPlus
```

### 2. Crear entorno virtual

```bash
python -m venv venv
venv\Scripts\activate
```

### 3. Instalar dependencias

```bash
pip install -r requirements.txt
```

### 4. Configurar variables de entorno

Copiar `.env.example` a `.env` y configurar:

```env
DEBUG=True
SECRET_KEY=your-secret-key
DB_NAME=evaluacion_virtual_db
DB_USER=root
DB_PASSWORD=
EMAIL_HOST_USER=your-email@gmail.com
EMAIL_HOST_PASSWORD=your-app-password
```

### 5. Crear base de datos MySQL

```sql
CREATE DATABASE evaluacion_virtual_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
```

### 6. Aplicar migraciones

```bash
python manage.py migrate
```

### 7. Crear superusuario

```bash
python manage.py createsuperuser
```

### 8. Ejecutar servidor de desarrollo

```bash
python manage.py runserver
```

Acceder a: `http://localhost:8000`

## Estructura del Proyecto

```
evaluacion_virtual/
├── evaluacion_virtual/    # Configuración principal del proyecto
├── usuarios/              # App de autenticación y gestión de usuarios
├── evaluaciones/          # App de exámenes y preguntas
├── templates/             # Plantillas HTML
├── static/                # CSS, JavaScript, imágenes
├── media/                 # Archivos subidos por usuarios
├── manage.py              # Utilidad de línea de comandos
└── requirements.txt       # Dependencias del proyecto
```

## Módulos

### 1. Autenticación y Autorización
- Login único para todos los usuarios
- Redirección automática según tipo de usuario
- Control de sesiones (60 minutos)
- Bloqueo de acceso por roles

### 2. Gestión de Usuarios
- Registro de candidatos por administrador
- Envío automático de credenciales
- Perfiles completos con información adicional
- Subida de foto de perfil

### 3. Banco de Preguntas
- CRUD completo de preguntas
- Organización por categorías
- 3 opciones de respuesta por pregunta
- Explicación para retroalimentación

### 4. Sistema de Examen
- 10 preguntas aleatorias
- Mezcla aleatoria de opciones
- Timer de 60 minutos
- Validación de intento único
- Cálculo automático de puntaje

### 5. Reportes
- Tabla de posiciones
- Filtros por fecha y búsqueda
- Indicadores visuales de desempeño
- Estadísticas en tiempo real

## Actores del Sistema

### Superusuario
- Acceso a Django Admin
- Control total del sistema

### Administrador
- Registrar candidatos
- Gestionar preguntas
- Ver ranking y estadísticas

### Candidato
- Realizar examen (1 intento)
- Ver resultados
- Actualizar perfil

## URLs Principales

- `/` - Página de inicio/login
- `/admin/` - Panel administrativo Django
- `/login/` - Formulario de login
- `/registrar-candidato/` - Registro de candidatos (admin)
- `/gestion-preguntas/` - Gestión de preguntas (admin)
- `/ranking/` - Tabla de posiciones (admin)
- `/examen/` - Examen del candidato
- `/resultado/` - Resultados del examen

## Configuración de Email

Para configurar el envío de emails:

1. Habilitar "contraseña de aplicación" en tu cuenta de Gmail
2. Actualizar variables de entorno:

```env
EMAIL_HOST=smtp.gmail.com
EMAIL_PORT=587
EMAIL_USE_TLS=True
EMAIL_HOST_USER=tu-email@gmail.com
EMAIL_HOST_PASSWORD=tu-contraseña-app
```

## Base de Datos

### Modelos Principales

- **Usuario**: Modelo personalizado con campos adicionales
- **Perfil**: Información complementaria del usuario
- **Categoria**: Categorías de preguntas
- **Pregunta**: Banco de preguntas
- **OpcionRespuesta**: Opciones de cada pregunta
- **Examen**: Registro de exámenes
- **Respuesta**: Respuestas de candidatos

## Seguridad

- ✅ Protección CSRF en formularios
- ✅ Protección contra inyección SQL (ORM)
- ✅ Validación de inputs
- ✅ Encriptación de contraseñas (PBKDF2)
- ✅ Control de permisos por roles
- ✅ Headers de seguridad

## Validaciones

### Cédula
- Solo números
- 8-12 dígitos
- Única en el sistema

### Email
- Formato válido
- Único en el sistema

### Teléfono
- Solo números
- Mínimo 10 dígitos

### Pregunta
- 20-500 caracteres
- Exactamente 1 respuesta correcta
- Máximo 3 opciones

## Desarrollo

### Crear migraciones después de cambiar modelos

```bash
python manage.py makemigrations
python manage.py migrate
```

### Crear datos de prueba

```bash
python manage.py loaddata fixtures/categorias.json
```

### Ejecutar pruebas

```bash
python manage.py test
```

## Despliegue en Producción

1. Cambiar `DEBUG = False`
2. Configurar `ALLOWED_HOSTS`
3. Usar base de datos MySQL externa
4. Configurar servicio de email
5. Servir archivos estáticos
6. Usar HTTPS
7. Configurar CORS si es necesario

## Licencia

Este proyecto es de uso exclusivo para la consultora de RR.HH.

## Soporte

Para soporte técnico, contactar con el equipo de desarrollo.
