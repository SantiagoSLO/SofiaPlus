from django.contrib import admin
from django.utils.html import format_html
from evaluaciones.models import Categoria, Pregunta, OpcionRespuesta, Examen, Respuesta, TipoExamen


@admin.register(TipoExamen)
class TipoExamenAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'num_preguntas', 'tiempo_limite_minutos', 'puntaje_aprobacion', 'intentos_maximos', 'activo', 'color_preview')
    list_filter = ('activo', 'fecha_creacion')
    search_fields = ('nombre', 'descripcion')
    readonly_fields = ('fecha_creacion', 'fecha_actualizacion')
    filter_horizontal = ('categorias',)
    
    fieldsets = (
        ('Información General', {
            'fields': ('nombre', 'descripcion', 'instrucciones', 'activo')
        }),
        ('Configuración del Examen', {
            'fields': ('num_preguntas', 'tiempo_limite', 'puntaje_aprobacion', 'intentos_maximos', 'categorias')
        }),
        ('Apariencia', {
            'fields': ('icono', 'color')
        }),
        ('Metadata', {
            'fields': ('fecha_creacion', 'fecha_actualizacion'),
            'classes': ('collapse',)
        }),
    )
    
    def tiempo_limite_minutos(self, obj):
        return f"{obj.tiempo_limite // 60} min"
    tiempo_limite_minutos.short_description = 'Tiempo'
    
    def color_preview(self, obj):
        return format_html(f'<span style="background-color: {obj.color}; padding: 5px 10px; border-radius: 3px; color: white;">{obj.color}</span>')
    color_preview.short_description = 'Color'


@admin.register(Categoria)
class CategoriaAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'icono_badge', 'color_preview', 'activa', 'contar_preguntas')
    list_filter = ('activa', 'fecha_creacion')
    search_fields = ('nombre', 'descripcion')
    readonly_fields = ('fecha_creacion', 'fecha_actualizacion')

    def icono_badge(self, obj):
        return format_html(f'<i class="{obj.icono}"></i> {obj.icono}')
    icono_badge.short_description = 'Icono'

    def color_preview(self, obj):
        return format_html(f'<span style="background-color: {obj.color}; padding: 5px 10px; border-radius: 3px; color: white;">{obj.color}</span>')
    color_preview.short_description = 'Color'

    def contar_preguntas(self, obj):
        return obj.preguntas.filter(activa=True).count()
    contar_preguntas.short_description = 'Preguntas Activas'


class OpcionRespuestaInline(admin.TabularInline):
    model = OpcionRespuesta
    extra = 3
    fields = ('texto', 'es_correcta', 'orden')


@admin.register(Pregunta)
class PreguntaAdmin(admin.ModelAdmin):
    inlines = [OpcionRespuestaInline]
    list_display = ('id', 'categoria', 'texto_preview', 'dificultad', 'activa', 'tiene_correcta')
    list_filter = ('categoria', 'dificultad', 'activa', 'fecha_creacion')
    search_fields = ('texto', 'categoria__nombre')
    readonly_fields = ('fecha_creacion', 'fecha_actualizacion')
    
    fieldsets = (
        ('Información General', {
            'fields': ('categoria', 'texto', 'dificultad', 'puntos', 'activa')
        }),
        ('Retroalimentación', {
            'fields': ('explicacion',)
        }),
        ('Metadata', {
            'fields': ('fecha_creacion', 'fecha_actualizacion'),
            'classes': ('collapse',)
        }),
    )

    def texto_preview(self, obj):
        return obj.texto[:100] + '...' if len(obj.texto) > 100 else obj.texto
    texto_preview.short_description = 'Pregunta'

    def tiene_correcta(self, obj):
        return format_html(
            '<span style="color: {};">{}</span>',
            'green' if obj.tiene_respuesta_correcta() else 'red',
            '✓' if obj.tiene_respuesta_correcta() else '✗'
        )
    tiene_correcta.short_description = 'Respuesta Correcta'


@admin.register(Examen)
class ExamenAdmin(admin.ModelAdmin):
    list_display = ('codigo', 'candidato', 'tipo_examen', 'estado', 'puntaje_obtenido', 'porcentaje_color', 'aprobado', 'fecha_fin')
    list_filter = ('estado', 'aprobado', 'tipo_examen', 'fecha_creacion')
    search_fields = ('codigo', 'candidato__username', 'candidato__cedula', 'tipo_examen__nombre')
    readonly_fields = ('codigo', 'fecha_creacion', 'fecha_actualizacion', 'porcentaje', 'aprobado')
    
    fieldsets = (
        ('Información del Candidato', {
            'fields': ('codigo', 'candidato', 'tipo_examen', 'estado')
        }),
        ('Control de Tiempo', {
            'fields': ('fecha_inicio', 'fecha_fin', 'tiempo_limite')
        }),
        ('Calificación', {
            'fields': ('puntaje_total', 'puntaje_obtenido', 'porcentaje', 'aprobado', 'completado')
        }),
        ('Metadata', {
            'fields': ('fecha_creacion', 'fecha_actualizacion'),
            'classes': ('collapse',)
        }),
    )

    def porcentaje_color(self, obj):
        if obj.porcentaje >= 80:
            color = 'green'
            etiqueta = 'Excelente'
        elif obj.porcentaje >= 60:
            color = 'blue'
            etiqueta = 'Bueno'
        elif obj.porcentaje >= 40:
            color = 'orange'
            etiqueta = 'Regular'
        else:
            color = 'red'
            etiqueta = 'Bajo'
        
        return format_html(
            '<span style="color: {}; font-weight: bold;">{:.2f}% ({})</span>',
            color, obj.porcentaje, etiqueta
        )
    porcentaje_color.short_description = 'Desempeño'


@admin.register(Respuesta)
class RespuestaAdmin(admin.ModelAdmin):
    list_display = ('examen', 'pregunta', 'es_correcta_icon', 'fecha_respuesta')
    list_filter = ('es_correcta', 'fecha_respuesta')
    search_fields = ('examen__codigo', 'pregunta__texto')
    readonly_fields = ('examen', 'pregunta', 'opcion_seleccionada', 'es_correcta', 'fecha_respuesta')

    def es_correcta_icon(self, obj):
        icon = '✓' if obj.es_correcta else '✗'
        color = 'green' if obj.es_correcta else 'red'
        return format_html('<span style="color: {}; font-weight: bold; font-size: 18px;">{}</span>', color, icon)
    es_correcta_icon.short_description = 'Correcta'
