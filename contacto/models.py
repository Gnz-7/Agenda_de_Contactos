from django.db import models
from datetime import date

# Create your models here.
class Contacto(models.Model):
    
    nombre = models.CharField(max_length=50, null=False)
    apellido = models.CharField(max_length=50, null=False)
    tel1 = models.IntegerField()
    tel2 = models.IntegerField()
    compañia = models.CharField(max_length=50, null=False)
    fecha_inclusion = models.DateField(default=date.today())
    
    def __str__(self):
        return self.nombre