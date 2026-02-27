from django.core.mail import send_mail
from django.template.loader import render_to_string
from django.conf import settings
from django.utils.html import strip_tags
import random
from evaluaciones.models import Pregunta, Examen, Respuesta


def enviar_credenciales(usuario, password):
    """Envía las credenciales de acceso al candidato por correo"""
    subject = 'Credenciales de Acceso - Evaluación Técnica'
    context = {
        'nombre': usuario.get_full_name(),
        'email': usuario.email,
        'password': password,  # En producción, nunca envíes contraseñas. Usa tokens.
        'enlace_login': f'{"http://localhost:8000" if settings.DEBUG else settings.ALLOWED_HOSTS[0]}/login/',
    }
    
    html_message = render_to_string('emails/credenciales.html', context)
    plain_message = strip_tags(html_message)
    
    try:
        send_mail(
            subject,
            plain_message,
            settings.DEFAULT_FROM_EMAIL,
            [usuario.email],
            html_message=html_message,
            fail_silently=False,
        )
        return True
    except Exception as e:
        print(f"Error al enviar email: {e}")
        return False


def generar_examen_aleatorio(candidato, tipo_examen=None, num_preguntas=10):
    """Genera un examen con preguntas aleatorias basado en el tipo de examen"""
    from evaluaciones.models import TipoExamen
    
    # Si hay tipo de examen, usar su configuración
    if tipo_examen:
        num_preguntas = tipo_examen.num_preguntas
        
        # Filtrar preguntas por categorías del tipo de examen
        if tipo_examen.categorias.exists():
            preguntas = Pregunta.objects.filter(
                activa=True,
                categoria__in=tipo_examen.categorias.all()
            )
        else:
            preguntas = Pregunta.objects.filter(activa=True)
    else:
        # Comportamiento anterior sin tipo de examen
        preguntas = Pregunta.objects.filter(activa=True)
    
    # Validar que hay suficientes preguntas
    if preguntas.count() < num_preguntas:
        return None
    
    # Seleccionar preguntas aleatorias
    preguntas_seleccionadas = random.sample(list(preguntas), num_preguntas)
    
    # Crear examen con el tipo
    examen_data = {'candidato': candidato}
    if tipo_examen:
        examen_data['tipo_examen'] = tipo_examen
        examen_data['tiempo_limite'] = tipo_examen.tiempo_limite
    
    examen = Examen.objects.create(**examen_data)
    
    # Crear respuestas (vacías) para cada pregunta
    for pregunta in preguntas_seleccionadas:
        Respuesta.objects.create(examen=examen, pregunta=pregunta)
    
    # NOTA: No modificamos el orden de las opciones aquí para evitar
    # conflictos con la restricción unique_together.
    # El ordenamiento aleatorio se hace en el template.
    
    return examen


def calcular_resultados(examen):
    """Calcula los resultados del examen"""
    respuestas_correctas = examen.respuestas.filter(es_correcta=True).count()
    total_respuestas = examen.respuestas.count()
    
    if total_respuestas == 0:
        return {
            'correctas': 0,
            'incorrectas': 0,
            'puntaje': 0,
            'porcentaje': 0,
            'aprobado': False
        }
    
    incorrectas = total_respuestas - respuestas_correctas
    puntaje = (respuestas_correctas / total_respuestas) * 100
    
    return {
        'correctas': respuestas_correctas,
        'incorrectas': incorrectas,
        'puntaje': int(puntaje),
        'porcentaje': puntaje,
        'aprobado': puntaje >= 60
    }


def obtener_desempeño(porcentaje):
    """Calcula el nivel de desempeño basado en el porcentaje"""
    if porcentaje >= 80:
        return {
            'nivel': 'Excelente',
            'color': 'success',
            'icono': 'fas fa-star',
            'mensaje': '¡Excelente desempeño!'
        }
    elif porcentaje >= 60:
        return {
            'nivel': 'Bueno',
            'color': 'info',
            'icono': 'fas fa-check-circle',
            'mensaje': '¡Buen trabajo!'
        }
    elif porcentaje >= 40:
        return {
            'nivel': 'Regular',
            'color': 'warning',
            'icono': 'fas fa-exclamation-triangle',
            'mensaje': 'Puedes mejorar'
        }
    else:
        return {
            'nivel': 'Bajo',
            'color': 'danger',
            'icono': 'fas fa-times-circle',
            'mensaje': 'Se recomienda estudiar más'
        }


def enviar_sms_via_twilio(to_number, body):
    """Helper opcional para enviar SMS usando Twilio. Requiere TWILIO_* en settings."""
    try:
        from twilio.rest import Client
        from django.conf import settings

        client = Client(settings.TWILIO_ACCOUNT_SID, settings.TWILIO_AUTH_TOKEN)
        message = client.messages.create(
            body=body,
            from_=settings.TWILIO_PHONE_NUMBER,
            to=to_number
        )
        return True, message.sid
    except Exception as e:
        return False, str(e)
