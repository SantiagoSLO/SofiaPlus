from django.db import models
from django.core.validators import MinLengthValidator, MaxLengthValidator, MinValueValidator
from usuarios.models import Usuario
import uuid
import random


class TipoExamen(models.Model):
    """Configuración de tipos de examen disponibles"""
    nombre = models.CharField(max_length=100, unique=True)
    descripcion = models.TextField(blank=True, help_text='Descripción del examen')
    instrucciones = models.TextField(blank=True, help_text='Instrucciones para el candidato')
    
    # Configuración del examen
    num_preguntas = models.IntegerField(default=10, validators=[MinValueValidator(1)])
    tiempo_limite = models.IntegerField(default=3600, help_text='Segundos (60 minutos = 3600)')
    puntaje_aprobacion = models.IntegerField(default=60, help_text='Porcentaje mínimo para aprobar')
    
    # Categorías incluidas en este tipo de examen
    categorias = models.ManyToManyField('Categoria', blank=True, related_name='tipos_examen')
    
    # Estado
    activo = models.BooleanField(default=True)
    icono = models.CharField(max_length=50, default='fas fa-file-alt', help_text='Clase FontAwesome')
    color = models.CharField(max_length=7, default='#007bff', help_text='Color en hexadecimal')
    
    # Control de intentos
    intentos_maximos = models.IntegerField(default=1, help_text='Número máximo de intentos permitidos')
    
    fecha_creacion = models.DateTimeField(auto_now_add=True)
    fecha_actualizacion = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = 'Tipo de Examen'
        verbose_name_plural = 'Tipos de Examen'
        ordering = ['nombre']

    def __str__(self):
        return self.nombre


class Categoria(models.Model):
    nombre = models.CharField(max_length=100, unique=True)
    descripcion = models.TextField(blank=True)
    icono = models.CharField(max_length=50, default='fas fa-book', help_text='Clase FontAwesome')
    color = models.CharField(max_length=7, default='#007bff', help_text='Color en hexadecimal')
    activa = models.BooleanField(default=True)
    fecha_creacion = models.DateTimeField(auto_now_add=True)
    fecha_actualizacion = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = 'Categoría'
        verbose_name_plural = 'Categorías'
        ordering = ['nombre']

    def __str__(self):
        return self.nombre


class Pregunta(models.Model):
    DIFICULTAD_CHOICES = (
        ('facil', 'Fácil'),
        ('medio', 'Medio'),
        ('dificil', 'Difícil'),
    )

    categoria = models.ForeignKey(Categoria, on_delete=models.CASCADE, related_name='preguntas')
    texto = models.TextField(
        validators=[
            MinLengthValidator(20, 'Mínimo 20 caracteres'),
            MaxLengthValidator(500, 'Máximo 500 caracteres')
        ]
    )
    explicacion = models.TextField(blank=True, help_text='Retroalimentación para el candidato')
    dificultad = models.CharField(max_length=20, choices=DIFICULTAD_CHOICES, default='medio')
    puntos = models.IntegerField(default=10, validators=[MinValueValidator(1)])
    activa = models.BooleanField(default=True)
    fecha_creacion = models.DateTimeField(auto_now_add=True)
    fecha_actualizacion = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = 'Pregunta'
        verbose_name_plural = 'Preguntas'
        ordering = ['-fecha_creacion']
        indexes = [
            models.Index(fields=['categoria', 'activa']),
        ]

    def __str__(self):
        return self.texto[:100]

    def tiene_respuesta_correcta(self):
        """Valida que tenga exactamente una respuesta correcta"""
        return self.opciones.filter(es_correcta=True).count() == 1


class OpcionRespuesta(models.Model):
    pregunta = models.ForeignKey(Pregunta, on_delete=models.CASCADE, related_name='opciones')
    texto = models.CharField(
        max_length=200,
        validators=[
            MinLengthValidator(1, 'Mínimo 1 carácter'),
            MaxLengthValidator(200, 'Máximo 200 caracteres')
        ]
    )
    es_correcta = models.BooleanField(default=False)
    orden = models.IntegerField(default=0)
    fecha_creacion = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'Opción de Respuesta'
        verbose_name_plural = 'Opciones de Respuesta'
        ordering = ['orden']
        unique_together = ('pregunta', 'orden')

    def __str__(self):
        return f"{self.pregunta.id} - {self.texto[:50]}"


class Examen(models.Model):
    ESTADO_CHOICES = (
        ('pendiente', 'Pendiente'),
        ('en_progreso', 'En Progreso'),
        ('completado', 'Completado'),
        ('cancelado', 'Cancelado'),
    )

    candidato = models.ForeignKey(
        Usuario,
        on_delete=models.CASCADE,
        related_name='examenes',
        limit_choices_to={'tipo_usuario': 'candidato'}
    )
    tipo_examen = models.ForeignKey(
        TipoExamen,
        on_delete=models.CASCADE,
        related_name='examenes',
        null=True,
        blank=True
    )
    codigo = models.CharField(max_length=36, unique=True, default=uuid.uuid4, editable=False)
    estado = models.CharField(max_length=20, choices=ESTADO_CHOICES, default='pendiente')
    
    # Control de tiempo
    fecha_inicio = models.DateTimeField(null=True, blank=True)
    fecha_fin = models.DateTimeField(null=True, blank=True)
    tiempo_limite = models.IntegerField(default=3600, help_text='Segundos (60 minutos = 3600)')
    
    # Puntajes
    puntaje_total = models.IntegerField(default=100)
    puntaje_obtenido = models.IntegerField(default=0)
    porcentaje = models.DecimalField(max_digits=5, decimal_places=2, default=0)
    
    # Estados
    aprobado = models.BooleanField(default=False)
    completado = models.BooleanField(default=False)
    
    fecha_creacion = models.DateTimeField(auto_now_add=True)
    fecha_actualizacion = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = 'Examen'
        verbose_name_plural = 'Exámenes'
        ordering = ['-fecha_creacion']
        indexes = [
            models.Index(fields=['candidato', 'estado']),
            models.Index(fields=['candidato', 'tipo_examen']),
        ]

    def __str__(self):
        tipo = self.tipo_examen.nombre if self.tipo_examen else "Sin tipo"
        return f"Examen {tipo} - {self.candidato.get_full_name()} - {self.get_estado_display()}"

    def calcular_puntaje(self):
        """Calcula el puntaje obtenido basado en respuestas correctas"""
        respuestas_correctas = self.respuestas.filter(es_correcta=True).count()
        puntos_por_pregunta = self.puntaje_total / self.respuestas.count() if self.respuestas.exists() else 0
        self.puntaje_obtenido = int(respuestas_correctas * puntos_por_pregunta)
        self.porcentaje = (self.puntaje_obtenido / self.puntaje_total * 100) if self.puntaje_total > 0 else 0
        # Usar el puntaje de aprobación del tipo de examen si existe
        puntaje_aprobacion = self.tipo_examen.puntaje_aprobacion if self.tipo_examen else 60
        self.aprobado = self.porcentaje >= puntaje_aprobacion
        self.save()

    def tiempo_restante(self):
        """Calcula el tiempo restante en segundos"""
        if self.fecha_inicio and self.estado == 'en_progreso':
            from django.utils import timezone
            elapsed = (timezone.now() - self.fecha_inicio).total_seconds()
            restante = max(0, self.tiempo_limite - elapsed)
            return restante
        return self.tiempo_limite

    def tiempo_agotado(self):
        """Verifica si se agotó el tiempo"""
        return self.tiempo_restante() <= 0


class Respuesta(models.Model):
    examen = models.ForeignKey(Examen, on_delete=models.CASCADE, related_name='respuestas')
    pregunta = models.ForeignKey(Pregunta, on_delete=models.CASCADE)
    opcion_seleccionada = models.ForeignKey(
        OpcionRespuesta,
        on_delete=models.CASCADE,
        null=True,
        blank=True
    )
    es_correcta = models.BooleanField(default=False)
    fecha_respuesta = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'Respuesta'
        verbose_name_plural = 'Respuestas'
        ordering = ['fecha_respuesta']
        unique_together = ('examen', 'pregunta')

    def __str__(self):
        return f"Respuesta a {self.pregunta.id} en examen {self.examen.id}"

    def calificar(self):
        """Determina si la respuesta es correcta"""
        if self.opcion_seleccionada:
            self.es_correcta = self.opcion_seleccionada.es_correcta
            self.save()
