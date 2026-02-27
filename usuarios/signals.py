from django.db.models.signals import post_save
from django.dispatch import receiver
from usuarios.models import Usuario, Perfil
import secrets
import string
from evaluaciones.utils import enviar_credenciales
from django.db import connection
from django.db import OperationalError


@receiver(post_save, sender=Usuario)
def crear_perfil(sender, instance, created, **kwargs):
    """Crear perfil cuando se crea un usuario"""
    if created:
        # Asegurar que la columna 'biografia' exista en la tabla antes de crear el perfil
        try:
            with connection.cursor() as cursor:
                cursor.execute(
                    "SELECT COUNT(*) FROM information_schema.COLUMNS WHERE TABLE_SCHEMA=DATABASE() AND TABLE_NAME=%s AND COLUMN_NAME=%s",
                    ['usuarios_perfil', 'biografia']
                )
                has_biografia = cursor.fetchone()[0] > 0

                if not has_biografia:
                    # Si existe la columna acentuada, renombrarla; sino, crearla
                    cursor.execute(
                        "SELECT COUNT(*) FROM information_schema.COLUMNS WHERE TABLE_SCHEMA=DATABASE() AND TABLE_NAME=%s AND COLUMN_NAME=%s",
                        ['usuarios_perfil', 'biografía']
                    )
                    has_accent = cursor.fetchone()[0] > 0
                    if has_accent:
                        cursor.execute("ALTER TABLE usuarios_perfil CHANGE `biografía` biografia TEXT")
                    else:
                        cursor.execute("ALTER TABLE usuarios_perfil ADD COLUMN biografia TEXT")
        except OperationalError:
            # Si falla el acceso a información del esquema, continuamos y dejamos que ORM intente crear
            pass

        Perfil.objects.create(usuario=instance)


@receiver(post_save, sender=Usuario)
def guardar_perfil(sender, instance, **kwargs):
    """Guardar perfil cuando se guarda el usuario"""
    # Evitar error si por alguna razón el perfil aún no existe
    try:
        perfil = instance.perfil
    except Exception:
        return
    perfil.save()


@receiver(post_save, sender=Usuario)
def enviar_credenciales_si_necesario(sender, instance, created, **kwargs):
    """Si el usuario candidato se creó sin contraseña usable, generar una y enviar por correo.

    Evita enviar duplicados cuando el registro ya genera y envía la contraseña.
    """
    if not created:
        return

    # Solo para candidatos
    if getattr(instance, 'tipo_usuario', None) != 'candidato':
        return

    # Si ya tiene una contraseña usable (p. ej. registrada por el formulario), no hacer nada
    if instance.has_usable_password():
        return

    # Generar contraseña temporal de 8 caracteres (letras y dígitos)
    alphabet = string.ascii_letters + string.digits
    password = ''.join(secrets.choice(alphabet) for _ in range(8))
    instance.set_password(password)
    instance.save(update_fields=['password'])

    # Enviar credenciales por correo (si la función falla, no interrumpe el flujo)
    try:
        enviar_credenciales(instance, password)
    except Exception:
        pass
