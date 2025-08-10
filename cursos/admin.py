from django.contrib import admin
from .models import Curso, Actividad 

# Clase de administración para el modelo Curso
class CursoAdmin(admin.ModelAdmin):
    list_display = (
        'nombre',
        'nivel',
        'precio',
        'duracion_horas',
        'disponible',
        'fecha_creacion',
        'ultima_actualizacion'
    )
    search_fields = (
        'nombre',
        'descripcion',
        'idioma'
    )
    date_hierarchy = 'fecha_creacion'
    list_filter = (
        'nivel',
        'disponible',
        'idioma',
        'fecha_creacion'
    )
    fieldsets = (
        ('Información Básica del Curso', {
            'fields': ('nombre', 'descripcion', 'imagen'),
            'description': 'Datos fundamentales para la identificación del curso.'
        }),
        ('Detalles y Características', {
            'fields': ('nivel', 'idioma', 'duracion_horas', 'precio', 'disponible'),
            'classes': ('collapse',),
            'description': 'Propiedades y configuración del curso.'
        }),
        ('Fechas y Trazabilidad (Automático)', {
            'fields': ('fecha_creacion', 'ultima_actualizacion'),
            'classes': ('wide', 'extrapretty'),
            'description': 'Campos gestionados automáticamente por el sistema.'
        }),
    )
    readonly_fields = (
        'fecha_creacion',
        'ultima_actualizacion'
    )

admin.site.register(Curso, CursoAdmin)


# Nueva clase de administración para el modelo Actividad
class ActividadAdmin(admin.ModelAdmin):
    list_display = (
        'clave_actividad',
        'nombre_actividad',
        'curso',
        'fecha_creacion',
    )
    search_fields = (
        'clave_actividad',
        'nombre_actividad',
        'descripcion_actividad',
        'curso__nombre',
    )
    list_filter = (
        'curso__nivel',
        'curso',
        'fecha_creacion',
    )
    date_hierarchy = 'fecha_creacion'
    readonly_fields = (
        'fecha_creacion',
    )
    fieldsets = (
        (None, {
            'fields': ('curso', 'clave_actividad', 'nombre_actividad'),
        }),
        ('Detalles de la Actividad', {
            'fields': ('descripcion_actividad',),
        }),
        ('Información de Registro', {
            'fields': ('fecha_creacion',),
            'classes': ('collapse',),
        }),
    )

admin.site.register(Actividad, ActividadAdmin)
