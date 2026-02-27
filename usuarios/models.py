from django.db import models
from django.contrib.auth.models import AbstractUser
from django.core.validators import RegexValidator
from django.utils import timezone

class Usuario(AbstractUser):
    TIPO_USUARIO_CHOICES = (
        ('superuser', 'Superusuario'),
        ('admin', 'Administrador'),
        ('candidato', 'Candidato'),
    )
    
    cedula = models.CharField(
        max_length=20,
        unique=True,
        validators=[RegexValidator(r'^\d{8,12}$', 'Solo números, 8-12 dígitos')],
        help_text='Número de cédula (8-12 dígitos)'
    )
    tipo_usuario = models.CharField(
        max_length=20,
        choices=TIPO_USUARIO_CHOICES,
        default='candidato'
    )
    foto = models.ImageField(
        upload_to='fotos_perfil/',
        null=True,
        blank=True,
        help_text='JPG/PNG, ruta de la foto de perfil'
    )
    telefono = models.CharField(
        max_length=20,
        blank=True,
        validators=[RegexValidator(r'^\d{10,}$', 'Solo números, mínimo 10 dígitos')],
    )
    fecha_registro = models.DateTimeField(auto_now_add=True)
    activo = models.BooleanField(default=True)
    
    # Campos de examen
    puntaje_examen = models.IntegerField(default=0)
    intento_examen = models.IntegerField(default=0)
    fecha_examen = models.DateTimeField(null=True, blank=True)
    examen_completado = models.BooleanField(default=False)

    class Meta:
        verbose_name = 'Usuario'
        verbose_name_plural = 'Usuarios'
        ordering = ['-fecha_registro']
        indexes = [
            models.Index(fields=['cedula']),
            models.Index(fields=['email']),
            models.Index(fields=['tipo_usuario']),
        ]

    def __str__(self):
        return f'{self.get_full_name()} ({self.cedula})'

    def es_administrador(self):
        return self.tipo_usuario in ('admin', 'superuser')

    def es_candidato(self):
        return self.tipo_usuario == 'candidato'

    def puede_hacer_examen(self, tipo_examen=None):
        """Verifica si el candidato puede hacer el examen.
        Si se especifica tipo_examen, verifica si puede hacer ese tipo específico.
        """
        from evaluaciones.models import Examen
        if not self.es_candidato():
            return False
        
        # Si no se especifica tipo, comportamiento anterior
        if tipo_examen is None:
            return not self.examen_completado
        
        # Verificar intentos para este tipo específico
        intentos_realizados = Examen.objects.filter(
            candidato=self,
            tipo_examen=tipo_examen,
            completado=True
        ).count()
        
        return intentos_realizados < tipo_examen.intentos_maximos


class Perfil(models.Model):
    usuario = models.OneToOneField(Usuario, on_delete=models.CASCADE, related_name='perfil')
    fecha_nacimiento = models.DateField(null=True, blank=True)
    direccion = models.CharField(max_length=255, blank=True)
    ciudad = models.CharField(max_length=100, blank=True)
    pais = models.CharField(max_length=100, default='Colombia')
    profesion = models.CharField(max_length=100, blank=True)
    titulo_academico = models.CharField(max_length=200, blank=True)
    experiencia = models.IntegerField(default=0, help_text='Años de experiencia')
    habilidades = models.TextField(blank=True, help_text='Separadas por comas')
    biografia = models.TextField(blank=True)
    
    # Red social y contacto
    linkedin = models.URLField(blank=True)
    github = models.URLField(blank=True)
    sitio_web = models.URLField(blank=True)
    
    fecha_creacion = models.DateTimeField(auto_now_add=True)
    fecha_actualizacion = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = 'Perfil'
        verbose_name_plural = 'Perfiles'

    def __str__(self):
        return f'Perfil de {self.usuario.get_full_name()}'
