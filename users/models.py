from django.contrib.auth.models import AbstractUser
from django.core.validators import RegexValidator
from django.db import models

from django.utils.translation import gettext_lazy as _


def validar_rut_chileno(value: str):
    rut = ''.join([c for c in value if c.isalnum()])
    if len(rut) < 2:
        raise ValueError(_('RUT inválido'))
    cuerpo, dv = rut[:-1], rut[-1].upper()
    suma = 0
    factor = 2
    for c in reversed(cuerpo):
        suma += int(c) * factor
        factor = 9 if factor == 7 else factor + 1
    dv_calculado = 11 - (suma % 11)
    dv_calculado = 'K' if dv_calculado == 10 else '0' if dv_calculado == 11 else str(dv_calculado)
    if dv_calculado != dv:
        raise ValueError(_('RUT inválido'))


class User(AbstractUser):
    username = models.CharField(
        _('nombre de usuario'),
        max_length=30,
        unique=True,
        validators=[RegexValidator(r'^[A-Za-z]{3,}$', _('El nombre de usuario debe tener mínimo 3 letras y solo letras.'))],
    )
    email = models.EmailField(_('correo electrónico'), unique=True)
    rut = models.CharField(_('RUT'), max_length=12, unique=True)
    is_cliente = models.BooleanField(_('cliente'), default=False)
    is_comercio = models.BooleanField(_('comercio'), default=False)

    REQUIRED_FIELDS = ['email', 'rut']
    EMAIL_FIELD = 'email'

    def save(self, *args, **kwargs):
        validar_rut_chileno(self.rut)
        super().save(*args, **kwargs)


class Comercio(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='comercio')
    nombre = models.CharField(_('nombre del comercio'), max_length=150)
    descripcion = models.TextField(_('descripción'), blank=True)
    aprobado = models.BooleanField(_('aprobado'), default=False)
    activo = models.BooleanField(_('activo'), default=True)
    motivo_rechazo = models.TextField(_('motivo de rechazo'), blank=True)
    creado_el = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = _('comercio')
        verbose_name_plural = _('comercios')

    def __str__(self):
        return self.nombre
