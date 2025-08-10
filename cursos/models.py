from django.db import models
from django.utils import timezone
from ckeditor.fields import RichTextField # Importar RichTextField para el editor WYSIWYG

class Curso(models.Model):
    NIVEL_CHOICES = [
        ('Basico', 'Básico'),
        ('Intermedio', 'Intermedio'),
        ('Avanzado', 'Avanzado'),
    ]

    nombre = models.CharField(
        max_length=200,
        verbose_name="Título del Curso"
    )
    descripcion = models.TextField(
        verbose_name="Descripción Detallada"
    )
    precio = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        verbose_name="Precio (USD)"
    )
    duracion_horas = models.IntegerField(
        verbose_name="Duración (horas)"
    )
    disponible = models.BooleanField(
        default=True,
        verbose_name="¿Disponible para Inscripción?"
    )
    nivel = models.CharField(
        max_length=20,
        choices=NIVEL_CHOICES,
        default='Basico',
        verbose_name="Nivel de Dificultad"
    )
    idioma = models.CharField(
        max_length=50,
        default='Español',
        verbose_name="Idioma del Curso"
    )

    imagen = models.ImageField(
        upload_to='cursos_imagenes/',
        blank=True,
        null=True,
        verbose_name="Miniatura del Curso"
    )
    fecha_creacion = models.DateTimeField(
        auto_now_add=True,
        verbose_name="Fecha de Creación"
    )
    ultima_actualizacion = models.DateTimeField(
        auto_now=True,
        verbose_name="Última Actualización"
    )

    class Meta:
        ordering = ['fecha_creacion']
        verbose_name = "Curso"
        verbose_name_plural = "Cursos"

    def __str__(self):
        return self.nombre

# Nuevo modelo para Actividades del Curso
class Actividad(models.Model):
    curso = models.ForeignKey(
        Curso,
        on_delete=models.CASCADE,
        related_name='actividades',
        verbose_name="Curso Asociado"
    )
    clave_actividad = models.CharField(
        max_length=50,
        unique=True,
        verbose_name="Clave de la Actividad"
    )
    nombre_actividad = models.CharField(
        max_length=200,
        verbose_name="Nombre de la Actividad"
    )
    descripcion_actividad = RichTextField(
        verbose_name="Descripción de la Actividad"
    )
    fecha_creacion = models.DateTimeField(
        auto_now_add=True,
        verbose_name="Fecha de Creación de Actividad"
    )

    class Meta:
        verbose_name = "Actividad del curso"
        verbose_name_plural = "Actividades del curso"
        ordering = ['fecha_creacion']

    def __str__(self):
        return f"{self.nombre_actividad} ({self.curso.nombre})"

