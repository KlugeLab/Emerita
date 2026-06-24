from django.db import models
from django.contrib.auth.models import User

# Create your models here.
class m_user(models.Model):
    usuario = models.OneToOneField(User, on_delete=models.SET_NULL, null=True)
    nombre_completo = models.CharField(max_length=300, default="")
    
    #rol = models.ForeignKey(Rol, on_delete=models.SET_NULL, null=True)
    #sucursal = models.ForeignKey(Sucursal, on_delete=models.PROTECT)

    activo = models.BooleanField(default=True)

    def __str__(self):
        return self.nombre_completo