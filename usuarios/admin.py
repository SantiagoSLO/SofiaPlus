from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from usuarios.models import Usuario, Perfil


@admin.register(Usuario)
class UsuarioAdmin(BaseUserAdmin):
    fieldsets = BaseUserAdmin.fieldsets + (
        ('Información Adicional', {
            'fields': ('cedula', 'tipo_usuario', 'foto', 'telefono', 'activo',
                      'puntaje_examen', 'intento_examen', 'fecha_examen', 'examen_completado')
        }),
    )
    
    list_display = ('username', 'email', 'get_full_name', 'cedula', 'tipo_usuario', 'activo')
    list_filter = ('tipo_usuario', 'activo', 'fecha_registro')
    search_fields = ('username', 'email', 'cedula', 'first_name', 'last_name')
    readonly_fields = ('fecha_registro', 'puntaje_examen', 'fecha_examen')
    
    add_fieldsets = BaseUserAdmin.add_fieldsets + (
        ('Información del Usuario', {
            'fields': ('cedula', 'tipo_usuario', 'telefono')
        }),
    )

    def get_full_name(self, obj):
        return obj.get_full_name()
    get_full_name.short_description = 'Nombre Completo'


@admin.register(Perfil)
class PerfilAdmin(admin.ModelAdmin):
    list_display = ('usuario', 'profesion', 'ciudad', 'pais')
    list_filter = ('pais', 'ciudad')
    search_fields = ('usuario__username', 'profesion', 'ciudad')
    readonly_fields = ('fecha_creacion', 'fecha_actualizacion')
